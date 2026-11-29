# bounty-scan

从 GitHub 捞带赏金的 open issue，按技术难度分档，让你先看能做的那些。

## 解决什么问题

GitHub 上挂着钱的 issue 不少，但翻起来很折磨：一页二十条，十九条是 WASM 内存布局、WGSL 着色器精度、编译器 codegen。对刚上手的人，翻半小时一条能做的都没有。

这个脚本把带赏金标签的 issue 全捞回来，按难度分三档，先把硬骨头筛掉：

- **好上手**：文档、翻译、CSS、测试、小重构
- **一般**：普通业务代码
- **很硬**：编译器、密码学、共识层、ZKP、SIMD

## 用法

需要 [GitHub CLI](https://cli.github.com/) 并已 `gh auth login`。

```bash
python3 bounty_scan.py                  # 默认 $50 起
python3 bounty_scan.py --min 20         # 降到 20 美元
python3 bounty_scan.py --all            # 硬骨头也列出来
python3 bounty_scan.py --md out.md      # 同时写一份 markdown 报告
```

## 输出长什么样

```
开始扫，门槛 $50+

  标签 bounty：40 条
  标签 💎 Bounty：40 条

[好上手] $80    2026-11-20  someone/docs-site
           Fix broken links in getting-started guide
           (属于 docs 类)
           https://github.com/someone/docs-site/issues/12

[很硬　] $225   2026-11-27  IES-BoilerRoom/wasm-component-canonical-abi
           Verify zero-reallocation UTF-8 frame lifting
           (涉及 wasm)
           https://github.com/IES-BoilerRoom/wasm-component-canonical-abi/issues/2

────────────────────────────────────────
共 2 条，好上手 1 条
```

## 判断该不该做

脚本只管筛，做之前自己过一遍：

1. **看复现步骤**。issue 正文里没写怎么复现的，跳过——作者自己都没想清楚。
2. **看评论区**。已经有人认领或者开了 PR 的，别抢。
3. **确认钱怎么付**。Algora、Polar、项目方直接转账，都是正常的；说不清渠道的先在 issue 里问一句。
4. **先跑通测试再动代码**。fork 下来，`pytest` 或 `npm test` 能过，才有资格改。

## 注意

- 有些仓库名带 `e2e-verify`、`demo`、`test`，那是验证赏金流程用的，钱可能不是真的
- 金额是从标题里正则抠出来的，可能有误，以 issue 正文为准
- 这个脚本只读 GitHub 公开 API，不需要 token 也能跑（有 `gh` 登录速度更快）

## 环境

Python 3.9+，只用标准库加 `gh` 命令行。

## License

MIT
