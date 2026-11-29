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

Skill 的本质是一个 Markdown 文件，靠**固定的文件名 `SKILL.md`** 被客户端识别，不靠后缀。

```
money-hunting/
├── SKILL.md      # 必须有，大写
└── (可选) 其他资源文件
```

必备三件：

| 项 | 要求 |
|---|---|
| 文件名 | `SKILL.md`，大写，不能叫 skill.md 或 index.md |
| 目录 | 一个目录，目录名建议等于 frontmatter 的 `name` |
| 开头 | YAML frontmatter，`---` 包住 `name` 和 `description` |

### Claude Code

```bash
cp -r money-hunting ~/.claude/skills/
```

### 支持 SKILL.md 的其他客户端

把 `money-hunting/` 整个目录放进该客户端的 skills 目录。目录名与 `name` 保持一致。

### 手动加载

任何能读文件的 AI 都能直接用：把 `money-hunting/SKILL.md` 的内容贴进系统提示即可。

### 关于 .skill 后缀

仓库里同时提供了 `money-hunting.skill`，它就是把目录打成 zip 后改的扩展名，方便某些客户端一次性导入。**它和 `money-hunting.zip` 字节完全相同**，如果你的客户端要 `.zip`，直接改名就行。

没有 `.skill` 生态的客户端，用目录 + `SKILL.md` 的方式最稳。

## 文件说明

| 文件 | 用途 |
|---|---|
| `bounty_scan.py` | 扫 GitHub 悬赏的脚本 |
| `money-hunting/SKILL.md` | 给 AI 读的作业流程 + 资源清单 |
| `money-hunting.zip` | skill 打包版 |
| `money-hunting.skill` | 同上，改了后缀，兼容要求 .skill 的客户端 |
| `README.md` | 英文说明 |
| `README.zh-CN.md` | 中文说明 |
