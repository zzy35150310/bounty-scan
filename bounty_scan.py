#!/usr/bin/env python3
"""bounty-scan —— 从 GitHub 捞低门槛悬赏，按能不能做排序

开源项目里挂了钱的 issue 一直不少，但大部分是编译器、密码学这种硬骨头。
这个脚本做的事很简单：把带赏金标签的 open issue 全捞回来，按技术难度分三档，
让你先看能做的那些。

用法：
    python3 bounty_scan.py                     # 默认扫，$50 以上
    python3 bounty_scan.py --min 20            # 门槛降到 $20
    python3 bounty_scan.py --md out.md         # 同时写一份 markdown
    python3 bounty_scan.py --all               # 连硬骨头一起列

需要 gh CLI 已登录（gh auth login）。只读 GitHub 公开 API，不改任何东西。
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field
from datetime import date

# 金额：$100 / 100 USD / 100 USDC / 100$
_AMOUNT_RE = re.compile(
    r"(?:US)?\$[\s]?(\d{1,6})|(\d{1,6})\s*(?:US)?\$|"
    r"(?:USD|USDC|usd|usdc)\s?(\d{1,6})|(\d{1,6})\s*(?:USD|USDC)",
)

# 一看到这些词就知道不是给新手的：编译原理、密码学、共识层、ZKP
_HARD = {
    "wasm", "webassembly", "wgsl", "glsl", "hlsl", "shader", "compil",
    "llvm", "assembler", "bytecode", "kernel", "hypervisor", "ebpf",
    "rustc", "zig", "quantum", "zkp", "zk-snark", "circuit", "elliptic",
    "cryptograph", "consensus", "bft", "p2p protocol", "differential privacy",
    "simd", "intrinsic", "codegen", "linker", "scheduler", "allocator",
}

# 这些词出现，说明活儿本身不难
_EASY = {
    "typo", "readme", "docs", "documentation", "comment", "translat",
    "i18n", "l10n", "changelog", "example", "tutorial", "guide",
    "css", "style", "html", "button", "ui", "layout", "responsive",
    "json", "yaml", "toml", "config", "lint", "format", "prettier",
    "accessibility", "aria", "alt text", "log message", "error message",
    "unused", "deprecat", "rename", "refactor small", "test coverage",
    "regression test", "add test", "validation message",
}

# 语言标签 → 上手难度印象分
_LANG_EASY = {"javascript", "typescript", "python", "css", "html", "markdown", "shell"}
_LANG_HARD = {"rust", "c", "c++", "zig", "assembly", "solidity", "haskell", "ocaml"}

TAGS = ["bounty", "Bounty", "💎 Bounty", "💰 Bounty", "bounty-open"]


@dataclass
class Item:
    title: str
    url: str
    repo: str
    amount: int
    created: str
    labels: list[str] = field(default_factory=list)
    level: str = "normal"
    reason: str = ""

    def to_row(self):
        return {
            "title": self.title,
            "url": self.url,
            "repo": self.repo,
            "amount": self.amount,
            "created": self.created,
            "level": self.level,
            "reason": self.reason,
        }


def gh(args: list[str]) -> list[dict]:
    env = {**os.environ}
    try:
        r = subprocess.run(["gh", *args], capture_output=True, text=True, env=env, timeout=120)
    except FileNotFoundError:
        sys.exit("找不到 gh 命令，先装 GitHub CLI 并 gh auth login")
    except subprocess.TimeoutExpired:
        print("  gh 超时，跳过这批", file=sys.stderr)
        return []
    if r.returncode != 0:
        msg = (r.stderr or "").strip().splitlines()
        if msg:
            print(f"  gh 报错：{msg[0][:120]}", file=sys.stderr)
        return []
    try:
        return json.loads(r.stdout)
    except json.JSONDecodeError:
        return []


def money_of(text: str) -> int:
    best = 0
    for m in _AMOUNT_RE.finditer(text):
        for g in m.groups():
            if g:
                v = int(g)
                if 1 <= v <= 500000:
                    best = max(best, v)
    return best


def grade(title: str, labels: list[str], repo: str = "") -> tuple[str, str]:
    """返回 (难度, 理由)。仓库名也纳入判断——很多硬项目的标题看不出技术栈。"""
    text = " ".join([title, repo, *labels]).lower()

    hard_hit = [w for w in _HARD if w in text]
    if hard_hit:
        return "hard", f"涉及 {hard_hit[0]}"

    easy_hit = [w for w in _EASY if w in text]
    if easy_hit:
        return "easy", f"属于 {easy_hit[0]} 类"

    langs = [l.lower() for l in labels if l.lower() in _LANG_EASY | _LANG_HARD]
    if any(l in _LANG_HARD for l in langs):
        return "hard", f"{langs[0]} 项目"
    if any(l in _LANG_EASY for l in langs):
        return "normal", f"{langs[0]} 项目"

    return "normal", ""


def collect(min_amount: int, limit: int, include_hard: bool, any_amount: bool = False) -> list[Item]:
    seen: set[str] = set()
    out: list[Item] = []

    for tag in TAGS:
        rows = gh([
            "search", "issues", "--label", tag, "--state", "open",
            "--limit", str(limit), "--sort", "created", "--order", "desc",
            "--json", "title,body,url,repository,createdAt,labels",
        ])
        if rows:
            print(f"  标签 {tag}：{len(rows)} 条")
        for r in rows:
            url = r.get("url", "")
            if not url or url in seen:
                continue
            seen.add(url)
            title = r.get("title", "")
            body = (r.get("body") or "")[:800]
            amount = money_of(title + " " + body)
            if amount == 0 and not any_amount:
                continue
            if amount and amount < min_amount:
                continue
            labels = [l.get("name", "") for l in (r.get("labels") or [])]
            repo_name = (r.get("repository") or {}).get("nameWithOwner", "")
            level, why = grade(title, labels, repo_name)
            if level == "hard" and not include_hard:
                continue
            out.append(Item(
                title=title, url=url,
                repo=(r.get("repository") or {}).get("nameWithOwner", ""),
                amount=amount, created=r.get("createdAt", "")[:10],
                labels=labels, level=level, reason=why,
            ))
    return out


def render_console(items: list[Item]):
    tag = {"easy": "好上手", "normal": "一般　", "hard": "很硬　"}
    for it in items:
        money = f"${it.amount}" if it.amount else "金额未知"
        print(f"[{tag[it.level]}] {money:<10} {it.created}  {it.repo}")
        print(f"           {it.title}")
        if it.reason:
            print(f"           ({it.reason})")
        print(f"           {it.url}")
        print()


def render_md(items: list[Item], min_amount: int) -> str:
    today = date.today().isoformat()
    easy = [i for i in items if i.level == "easy"]
    normal = [i for i in items if i.level == "normal"]
    hard = [i for i in items if i.level == "hard"]

    lines = [
        f"# 开源悬赏扫描 · {today}",
        "",
        f"门槛 ${min_amount}+，共 {len(items)} 条。"
        f"好上手 {len(easy)} 条（合计 ${sum(i.amount for i in easy)}），"
        f"一般 {len(normal)} 条，硬骨头 {len(hard)} 条。",
        "",
    ]

    def table(name: str, group: list[Item]):
        if not group:
            return
        lines.extend([
            f"## {name}",
            "",
            "| 金额 | 项目 | 标题 | 创建 |",
            "|---|---|---|---|",
        ])
        for i in sorted(group, key=lambda x: -x.amount):
            t = i.title.replace("|", "\\|")[:70]
            lines.append(f"| ${i.amount} | {i.repo} | [{t}]({i.url}) | {i.created} |")
        lines.append("")

    table("好上手", easy)
    table("一般", normal)
    if hard:
        table("硬骨头（不建议新手碰）", hard)

    lines.extend([
        "---",
        "",
        "怎么判断该不该做：",
        "",
        "1. 先看 issue 正文有没有明确复现步骤，没有的跳过",
        "2. 看评论区有没有人已经在做，有人占了就别抢",
        "3. 确认赏金怎么付：Algora / Polar / 项目方直付，说不清的先问",
        "4. 先 fork 跑通测试，再动代码",
        "",
    ])
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description="扫 GitHub 上的低门槛开源悬赏")
    ap.add_argument("--min", type=int, default=50, help="最低金额，默认 50 美元")
    ap.add_argument("--limit", type=int, default=60, help="每个标签拉多少条")
    ap.add_argument("--md", default="", help="写成 markdown 到这个路径")
    ap.add_argument("--all", action="store_true", help="硬骨头也列出来")
    ap.add_argument("--any", action="store_true", help="没写金额的也列出来（标为未知）")
    args = ap.parse_args()

    print(f"开始扫，门槛 ${args.min}+\n")
    items = collect(args.min, args.limit, args.all, args.any)

    if not items:
        print("没扫到符合条件的，试试 --min 20 或 --all")
        return

    order = {"easy": 0, "normal": 1, "hard": 2}
    items.sort(key=lambda i: (order[i.level], -i.amount))

    render_console(items)

    easy = [i for i in items if i.level == "easy"]
    print("─" * 60)
    print(f"共 {len(items)} 条，好上手 {len(easy)} 条")
    if easy:
        print(f"好上手合计 ${sum(i.amount for i in easy)}，先看这几条：")
        for i in easy[:5]:
            print(f"  ${i.amount:<5} {i.url}")

    if args.md:
        with open(args.md, "w", encoding="utf-8") as f:
            f.write(render_md(items, args.min))
        print(f"\n报告已写入 {args.md}")


if __name__ == "__main__":
    main()
