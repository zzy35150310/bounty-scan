# 安装

两种东西可以分开用。

## 1. 脚本

```bash
git clone https://github.com/zzy35150310/bounty-scan.git
cd bounty-scan
gh auth login          # 只需一次
python3 bounty_scan.py --min 30
```

Python 3.9+，无第三方依赖。

## 2. Skill

Skill 就是 Markdown 文件，文件名必须是 `SKILL.md`，放在以 skill 名命名的目录里。

目录结构：

```
money-hunting/
└── SKILL.md
```

### Claude Code

```bash
cp -r money-hunting ~/.claude/skills/
```

### 其他支持 SKILL.md 的客户端

把 `money-hunting/` 整个目录放进该客户端的 skills 目录即可。目录名和 frontmatter 里的 `name` 保持一致。

### 手动加载

任何能读文件的 AI 都可以直接读 `money-hunting/SKILL.md`，把它当作系统提示的一部分。

## 文件说明

| 文件 | 用途 |
|---|---|
| `bounty_scan.py` | 扫 GitHub 悬赏的脚本 |
| `money-hunting/SKILL.md` | 给 AI 读的作业流程 + 资源清单 |
| `money-hunting.zip` | skill 打包版，方便分发 |
| `README.md` | 英文说明（项目介绍 + 赚钱渠道合集） |
| `README.zh-CN.md` | 中文说明 |
