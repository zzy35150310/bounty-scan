---
name: money-hunting
description: 用户想赚钱、找活干、缺钱时用。先问清年龄与收款能力再给方案，不要推荐走不通的路。内含数据源地图（GitHub/Algora/Polar/HackerOne/Immunefi/Bugcrowd/RemoteOK/Remotive）、工具仓库清单（crawl4ai/playwright/patchright/camoufox/nuclei/httpx）、20 条可执行赚钱路子、收款链路详解、骗局特征库和输出模板。When the user wants to earn money, find gigs, or is short on cash: ask age and payout ability first, then pick a path that actually works, and never suggest KYC-gated platforms to someone who cannot pass them.
---

# 找钱手册

配套脚本：同仓库的 `bounty_scan.py`（扫 GitHub 悬赏用）

这份文档写给两类读者：**给用户找路子的 AI**，和**想自己干的人**。冗余是刻意的——同一个结论会在不同位置重复，因为真实场景下没人会从头读到尾。

---

# 第零章 先别给方案

用户说"想赚钱"，AI 最容易犯的错是立刻推荐一个自己想得到的平台。**九成情况下那个推荐是错的**，因为少了三个前提。

## 必问的三件事

### 1. 多少岁

18 岁是硬分界线，不是建议线：

| 平台 | 年龄要求 | 验证方式 |
|---|---|---|
| HackerOne | 18+ | 第三方证件核验 + 活体自拍，一年一次 |
| Immunefi | 18+ | 部分项目要 KYC，部分不要（看 `kyc` 字段） |
| 币安 / OKX | 18+ | 身份证 + 人脸 |
| PayPal（中国区） | 18+ | 身份证 + 银行卡 |
| 微信支付 | 16+ 可自助实名 | 身份证 + 人脸，不绑卡也能完成 |
| 支付宝 | 16+ | 同上 |
| 银行卡 | 16+，未满需监护人 | 网点办理 |
| 闲鱼开店 | 实名 + 人脸 | 阿里体系 |
| Fiverr / Upwork | 18+ | 护照或身份证 |

**未成年能做的**：GitHub 开源悬赏（只要账号）、给认识的人干活收现金、父母账户代收。
**未成年做不了的**：所有 KYC 平台、所有跨境收款、所有交易所。

问年龄的时候不要绕弯子，直接问。用户可能不愿意说，那就按"最保守"假设——按未成年设计路线。

### 2. 钱往哪儿收

这一条比第一条更致命，因为很多人有年龄但没收款能力。

| 收款方式 | 需要什么 | 到账形态 |
|---|---|---|
| 现金 | 无 | 立刻 |
| 微信转账 | 微信实名 | 零钱，可直接消费 |
| 支付宝转账 | 支付宝实名 | 余额，可直接消费 |
| 银行卡 | 开户 | 人民币 |
| 父母代收 | 他们配合 | 他们账户，再转 |
| PayPal | 18+ 实名 + 绑卡 | 美元 → 提现到卡 |
| 银行电汇 | 银行卡 + SWIFT 信息 | 美元 → 人民币 |

**关键**：问"你有没有银行卡"，不要问"你能不能收钱"。很多人以为自己能收，其实只能收微信红包。

### 3. 多久要见钱

| 周期 | 只能走 |
|---|---|
| 今天 | 现金、微信转账、父母给 |
| 这周 | 给身边人干活、小额代做 |
| 这一个月 | 开源悬赏、代做复购、数据标注 |
| 三个月以上 | 漏洞赏金、内容分成、做产品 |

**用户说"急用钱"的时候，所有"周期一个月以上"的方案都不要提。** 提了就是浪费他的时间。

---

# 第一章 路线选择

## 按条件查表

| 条件组合 | 能走的路 | 不要提的 |
|---|---|---|
| 未成年 + 无银行卡 | 现金、父母代收 | 一切平台、一切跨境 |
| 未成年 + 有微信实名 | 加：接单收转账 | 同上 |
| 成年 + 无银行卡 | 加：开源悬赏（GitHub 账号即可） | 跨境（提不出） |
| 成年 + 有银行卡 | 全部 | — |
| 成年 + 能过 KYC | 加：漏洞赏金、交易所 | — |

## 按见钱速度排

1. **现金**（当天）—— 给同学、邻居、亲戚干活
2. **微信/支付宝转账**（当天到一周）—— 代做、接单
3. **开源悬赏**（1 周 - 1 个月）—— GitHub 账号就行
4. **数据标注**（一周结算）—— 要实名
5. **漏洞赏金**（1-3 个月）—— 要 18 岁
6. **内容分成**（3-6 个月）—— 要作品火

---

# 第二章 数据源地图

这一章是给 AI 用的：每个源写清楚怎么抓、返回什么、有什么坑。

## 2.1 GitHub 悬赏（最推荐）

**为什么推荐**：只要 GitHub 账号，不问年龄，不问身份，钱由项目方或平台付。

**怎么抓**：

```bash
# 基础搜索
gh search issues --label bounty --state open --limit 60 \
  --json title,body,url,repository,createdAt,labels

# 值得扫的标签（都要试，覆盖面差很多）
gh search issues --label "bounty"         --state open --limit 60 --json title,body,url,repository,createdAt,labels
gh search issues --label "Bounty"         --state open --limit 60 --json title,body,url,repository,createdAt,labels
gh search issues --label "💎 Bounty"      --state open --limit 60 --json title,body,url,repository,createdAt,labels
gh search issues --label "💰 Bounty"      --state open --limit 60 --json title,body,url,repository,createdAt,labels
gh search issues --label "bounty-open"    --state open --limit 60 --json title,body,url,repository,createdAt,labels

# 低门槛的另外两个标签（不一定有钱，但要求低）
gh search issues --label "good first issue" --state open --limit 50 --json title,url,repository
gh search issues --label "help wanted"      --state open --limit 50 --json title,url,repository
```

**返回字段**：`title`、`body`、`url`、`repository.nameWithOwner`、`createdAt`、`labels[].name`

**三个坑**：

1. **`bounty` 标签被滥用**。大量仓库拿它当普通标签，根本不挂钱。实测扫 135 条，标题带金额的只有 5 条，正文带金额的再加几条。所以脚本要同时看 title 和 body。
2. **金额格式乱七八糟**。`$100`、`100 USD`、`100 USDC`、`💰 150`、`($200)` 都见过。正则要宽松。
3. **仓库名带 `e2e-verify`、`demo`、`test`、`pipeline` 的多半是假的**。那是别人在测试赏金流程能不能跑通，钱不是真给。

**金额解析用的正则**（实测够用）：

```python
r"(?:US)?\$[\s]?(\d{1,6})|(\d{1,6})\s*(?:US)?\$|(?:USD|USDC)\s?(\d{1,6})|(\d{1,6})\s*(?:USD|USDC)"
```

**难度分级词表**（判断能不能做）：

```
硬：
wasm webassembly wgsl glsl hlsl shader compil llvm assembler bytecode
kernel hypervisor ebpf rustc zig quantum zkp zk-snark circuit elliptic
cryptograph consensus bft p2p protocol differential privacy simd intrinsic
codegen linker scheduler allocator

易：
typo readme docs documentation comment translat i18n l10n changelog
example tutorial guide css style html button ui layout responsive
json yaml toml config lint format prettier accessibility aria alt text
log message error message unused deprecat rename refactor test coverage
```

## 2.2 Algora（已转型，别再推）

**状态：2026-11-30 实测，`algora.io/bounties` 返回 404，站点已转型为工程师猎头**，首页写的是 "HIRE YOUR COMPETITORS' BEST ENGINEERS"，不再做开源悬赏。

旧教程里推荐 Algora 的都过时了。

## 2.3 Polar

**地址**：https://polar.sh

**特点**：开源项目变现平台，有 issue 悬赏功能。

**接口**：有公开 API，`https://api.polar.sh/v1/`，需要看文档。

**付款**：Stripe。

## 2.4 HackerOne

**地址**：https://hackerone.com/opportunities/all/search

**抓取要点**：

```
筛选参数：
?bbp=true              # 只看有赏金的（Bounty）
?ordering=Newest+programs
```

**关键操作**：

1. 页面是 React，用 playwright 渲染
2. 项目卡片上有三个数字：`时钟图标 数字` = 平均首次响应（小时）、`人形图标 数字` = 参与人数、`对勾 数字%` = 响应效率
3. **参与人数 < 50 才有戏，< 10 是金矿**
4. 点进项目看 `Scope`，scope 是 GitHub 仓库的比是域名的好挖（不用碰生产环境）

**提交前必须过 KYC**：

> Rules of Engagement and ID Verification are both required to become ID verified. You'll need to be ID verified to submit reports to bug bounty programs.

免费，第三方核验，厂商看不到证件。但**必须拍证件实物 + 活体自拍**，只有证件号不行。

**付款方式**：PayPal、银行电汇（Currencycloud）、Coinbase（USDC/BTC）。**没有支付宝和微信**。

**提现三件套**：身份验证 + 收款方式 + W-8BEN 税表，缺一样都不打款。

## 2.5 Immunefi（免 KYC 的那批）

**地址**：https://immunefi.com/bug-bounty/

**核心技巧**：项目列表页的源码里，每个项目带这些字段：

```json
{
  "slug": "sky",
  "url": "/bug-bounty/sky/information/",
  "kyc": false,
  "maxBounty": 10000000,
  "pausedAt": null
}
```

**用一段 python 就能筛出免 KYC 的**：

```python
import re, json
s = open('immunefi.html').read().replace('\\"', '"')
pat = r'\{"contentfulId":"[^"]*","slug":"([^"]*)","url":"([^"]*)","launchDate":"[^"]*","updatedDate":"[^"]*","pausedAt":(null|"[^"]*"),"kyc":(true|false),"maxBounty":(\d+)'
items = []
for m in re.finditer(pat, s):
    slug, url, paused, kyc, mb = m.groups()
    if kyc == 'false' and paused == 'null':
        items.append((int(mb), slug))
items.sort(reverse=True)
```

**实测结果**：152 个项目里 62 个 `kyc: false`。

**但千万别只看 kyc**：还要看**提交费**。

- 有的项目是 `0 credits`，免费提交
- 有的项目要 `75 credits`（约 $75 USDC）
- **判无效或 out of scope 时 credits 不退**

所以选项目顺序是：`kyc: false` → **`0 credits`** → 赏金高的 → 有 websites_and_applications scope 的。

**Studio 是坑**：申请之后要 24 小时内买 300 credits（$300）才能用。没钱别碰。

## 2.5b 实测记录：2026-11-30 这次找活的全过程

写在这里，省得下次重复踩。

### PayPal 国际版注册

走完了：美区注册页 → 选 United States → 填邮箱密码。

**卡在三处**：

1. 填了邮箱后提示 **"Welcome back! We found an existing account"** —— 这个邮箱注册过
2. 转密码重置，提交后跳到 `authflow/verification-failed`
3. 页面写 **"We're having trouble making sure it's you"** —— 风控拦了

**触发风控的三个因素**：代理 IP（非住宅）、全新浏览器指纹、中国邮箱。

**结论**：PayPal 国际版在代理环境下注册或找回，大概率过不了风控。就算过了，提现要当地银行账户。

### GitHub bounty 标签的实际情况

扫了 5 个标签共 185 条：

- 标题带金额：5 条
- 正文带金额：再加几条
- 剩下全没标金额

抽查 `odiseo159-beep/mergit-demo` 的 $50 任务，正文写着：

> Anyone can fund this issue with **free test ETH** from faucet.giwa.io (**it has no real value**)

**测试网假钱。** 仓库名带 `mergit-demo`、赛季节奏（"Season 0 runs Nov 21 to Nov 28"），都是测试项目。

**判据**：正文出现 `faucet`、`testnet`、`no real value`、`points`、`leaderboard` 的，基本都是假钱。

### 真给钱的长什么样

`IES-BoilerRoom/wasm-component-canonical-abi` 那类：标题直接写 `Reward $225 USDC`，有具体技术要求，仓库是真项目。**代价是门槛高**，新手碰不了。

### 这一轮的结论

对"未成年 + 无银行卡"的人：

| 环节 | 能不能过 |
|---|---|
| 找到活 | 能 |
| 干成活 | 能 |
| 钱打进来 | **不能** |

**卡点不在赚钱，在收款。** 任何跨境平台的钱最终都要落到实名账户上，这是全链路唯一绕不过的环节。

## 2.6 Bugcrowd

**地址**：https://bugcrowd.com/programs

**特点**：注册只要邮箱，提交不收费。赏金通过 PayPal 结算。

**门槛**：比 HackerOne 低，有些项目不强制 KYC，但提现要。

## 2.7 补天 / 漏洞盒子（国内）

| | 补天 | 漏洞盒子 |
|---|---|---|
| 地址 | https://www.butian.net | https://www.vulbox.com |
| 注册 | 手机号 | 手机号 |
| 提交 | 要实名 | 要实名 |
| 结算 | 积分 → 换京东卡（卡密微信发） | 现金 → 银行卡 |
| 优点 | **京东卡不用银行卡，微信收卡密** | 赛季奖金池 |
| 缺点 | 要实名 | 要实名 + 银行卡 |

**补天这条路对没银行卡的人有意义**：赚库币 → 换京东 E 卡 → 卡密发微信 → 卡能买东西。

## 2.8 远程工作板

**RemoteOK（有免费 JSON API）**：

```bash
curl -s https://remoteok.com/api | python3 -m json.tool | head -80
```

返回 JSON 数组，每条有 `position`、`company`、`salary_min`、`salary_max`、`tags`、`url`。

**Remotive（有免费 JSON API）**：

```bash
curl -s "https://remotive.com/api/remote-jobs?limit=20"
curl -s "https://remotive.com/api/remote-jobs?category=software-dev"
```

**We Work Remotely**：有 RSS，`https://weworkremotely.com/categories/remote-programming-jobs.rss`

**Hacker News**：每月 1 号有 "Ask HN: Who is hiring"，直接回复联系，不用过平台。

## 2.9 自由职业平台

| 平台 | 地址 | 结算 | 抽成 | 门槛 |
|---|---|---|---|---|
| Fiverr | https://www.fiverr.com | PayPal / 银行 | 20% | 18+ |
| Upwork | https://www.upwork.com | 同上 | 10-20% | 18+ |
| 猪八戒 | https://www.zbj.com | 支付宝 | 10-20% | 实名 |
| 一品威客 | https://www.epwk.com | 支付宝 | 同上 | 实名 |

**Fiverr 的玩法**：不是投标，是挂服务（gig）。买家主动找上门。所以关键是**主图和定价**，不是提案。

**Upwork 的玩法**：投标制，每条 proposal 都要写。AI 写提案是这里的核心优势——两分钟一条，别人写一条要十五分钟。

---

# 第三章 工具仓库

全部实测能访问，星数为写作时数据。

## 3.1 抓网页

### crawl4ai（88k）

**用途**：网页转成干净 markdown，专为喂 LLM 设计。

```bash
pip install crawl4ai
crawl4ai-setup          # 装依赖，第一次要跑
crawl4ai --url https://example.com --output md
```

**坑**：装 `crawl4ai` 不要装 `crawl4ai[all]`，后者会拉 torch 和 transformers，几个 GB。

### httpx（ProjectDiscovery）

**用途**：批量探活、取标题、抓指纹，做资产测绘的标配。

```bash
cat domains.txt | httpx -title -status-code -tech-detect -silent
```

### curl_cffi

**用途**：伪装浏览器 TLS 指纹的 HTTP 客户端，绕过基础反爬。

```python
from curl_cffi import requests
r = requests.get("https://example.com", impersonate="chrome")
```

**为什么重要**：普通 requests 的 TLS 握手特征一眼就被识别，这个伪装成真 Chrome。

### scrapy

**用途**：大规模爬虫框架，适合要抓几千页的场景。学习曲线陡，简单任务别用。

## 3.2 操作浏览器

### playwright（101k）

**用途**：浏览器自动化标准。多浏览器、自动等待、无障碍快照。

```python
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(headless=False)
    page = b.new_page()
    page.goto("https://example.com")
    print(page.title())
```

**关键能力**：`connect_over_cdp()` 可以连本机已经在跑的浏览器，**保留登录态**——这是最实用的一招。

### patchright（5.3k）

**用途**：打过补丁的 playwright，专治反检测。

**装法**：

```bash
pip install patchright
patchright install chromium
```

**核心用法**（连本机 Edge，带登录态）：

```python
from patchright.async_api import async_playwright
async with async_playwright() as p:
    b = await p.chromium.connect_over_cdp("http://127.0.0.1:9222")
    page = b.contexts[0].pages[0]
```

**实测效果**：普通 playwright 在 Cloudflare 前面几秒就被拦，patchright 能过大部分。

### camoufox（14k）

**用途**：反检测 Firefox，指纹伪装比 patchright 更彻底。适合被封得狠的目标。

```bash
pip install "camoufox[geoip]"
python -m camoufox fetch
```

### browser-use（122k）

**用途**：让 LLM 用自然语言操作浏览器。你说"去小红书搜 XX 并整理前五条"，它自己点。

**代价**：慢（每步要截图 + 推理），贵（要模型 API）。

### stagehand（26k）

**用途**：AI 原生浏览器 SDK，TypeScript 生态。在 playwright 上加了一层自然语言接口。

## 3.3 Agent 与自动化

| 仓库 | 星 | 用途 |
|---|---|---|
| [All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands) | 95k | 开源软件工程师 agent，能自己读代码改 bug |
| [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | 92k | MCP 官方服务器合集，把外部工具接进模型 |
| [n8n-io/n8n](https://github.com/n8n-io/n8n) | — | 可视化工作流，接几百种 SaaS，做自动化交付用 |

## 3.4 安全（做漏洞赏金）

| 仓库 | 用途 | 命令 |
|---|---|---|
| [PayloadsAllTheThings](https://github.com/swisskyrepo/PayloadsAllTheThings) | payload 大全 | 查表用 |
| [nuclei](https://github.com/projectdiscovery/nuclei) | 模板化漏洞扫描 | `nuclei -u https://target -t cves/` |
| [subfinder](https://github.com/projectdiscovery/subfinder) | 子域枚举 | `subfinder -d example.com -all` |
| [gobuster](https://github.com/OJ/gobuster) | 目录爆破 | `gobuster dir -u https://t -w list.txt` |
| [Arjun](https://github.com/s0md3v/Arjun) | HTTP 参数发现 | `arjun -u https://t/api` |

## 3.5 生成钱包

```bash
pip install eth-account
```

```python
from eth_account import Account
Account.enable_unaudited_hdwallet_features()
acct, mnemonic = Account.create_with_mnemonic(num_words=12)
print("助记词:", mnemonic)
print("地址:", acct.address)
```

**助记词就是钱。** 丢了找不回，没有客服。别截图、别存手机、别发给任何人——包括 AI。

---

# 第四章 二十条路子

按"多久见到钱"排，每条写清楚客户、价格、AI 干什么、你需要干什么。

## 当天到一周

### 1. 给同学做作业辅助
**别碰代写**。只做排版、美化、画图、做表格。
价格 5-20 元。门槛零。直接在班里问。

### 2. 卖自己做的小游戏
会做游戏的话，5-10 块一个卖给同学。你有别人没有的东西。

### 3. 帮邻居干活
遛狗 10-20/次、取快递 5/次、倒垃圾 5/次、看孩子 20-30/小时。
在小区群里说一句，或者直接敲门。**11 岁的孩子开口，大人一般不好意思拒绝。**

### 4. 帮人修电脑 / 装软件
重装系统 30-50、清灰 20、装软件 10。会就行，不需要证。

## 一周到一个月

### 5. PPT 代做
学生 50-120、商务 100-300。AI 出初稿，你排版、改到满意。
**客户在哪儿**：小红书、QQ群、班级群、闲鱼（父母账号）。

### 6. 简历优化
30-80 一份。AI 改写措辞，你判断岗位匹配。

### 7. 文案代写
小红书笔记 20-100/条、公众号 50-200/篇、短视频脚本 50-200/条。

### 8. 小脚本 / 小工具
批量改文件名、格式转换、定时任务，50-300 一个。
**客户在哪儿**：问身边开店的人"你每天有什么重复的活"。

### 9. 爬虫 / 数据采集
抓竞品价格、抓行业数据，100-500。
**注意**：只抓公开数据，别碰要登录的。

### 10. Excel 自动化
把手工做的表格做成自动汇总，100-500。财务、行政、小老板都需要。

### 11. 开源悬赏
GitHub 上带 bounty 标签的 issue，$20-500。
**这是唯一不看年龄、不看身份、不用本金的平台活。**

### 12. 数据标注 / RLHF
Outlier $15-25/时、DataAnnotation $20+/时（要英文）。
国内众包 15-30 元/时（要实名）。
**这是时间换钱，不是杠杆，只适合过渡。**

## 一个月到三个月

### 13. 视频剪辑
短视频 30-150/条，长视频按分钟算。AI 切片加字幕，你把节奏。

### 14. 配音
10-50/百字。AI 配音，你纠发音和语气。

### 15. 技术写作
README 重写 30-100、API 文档 100-400、教程 80-300。
**AI 起草，你逐条验证示例能跑**——这是全部价值。

### 16. 翻译（中英）
0.03-0.10 元/字。AI 出稿，你校语感和术语。

### 17. 电商详情页 / 主图
按 SKU 批量 30-150。AI 抠图合成，你调风格。

## 三个月以上

### 18. 漏洞赏金
HackerOne / Immunefi / Bugcrowd / 补天。
$50-$15000，但要 18 岁 + 几个月积累。
**别信"随便挖挖就能赚钱"**，九成时间是排除，不是发现。

### 19. 做小产品上架
创游世界游戏分成、微信小程序、浏览器插件。
上限高、周期长、成功率低，但成本几乎为零。

### 20. 内容账号
B站、抖音、公众号流量分成。3-6 个月起，别指望救急。

---

# 第五章 收款链路

## 人民币

| 方式 | 需要 | 卡在哪 |
|---|---|---|
| 现金 | 无 | 只能当面 |
| 微信零钱 | 实名（16+，身份证+人脸） | 未满 16 开不了 |
| 支付宝余额 | 同上 | 同上 |
| 银行卡 | 16+，未满要监护人 | 网点办理 |

## 跨境

**链路**：平台 → PayPal / 电汇 / USDC → 提现到银行卡 → 支付宝/微信 → 花掉

**每一环都要 KYC**：

1. PayPal 中国区注册要身份证 + 银行卡
2. 银行电汇要本人账户
3. 交易所（币安、OKX）要 18 岁实名

**核心事实**：能绕开实名的只有钱包地址那一段。**一旦要变成人民币，必然进入实名体系**，转几道都一样。

## 加密钱包

**用得上的场景**：Immunefi 打 USDC 到地址（免 KYC 项目）。

**怎么弄**：
- Trust Wallet（手机 App）
- MetaMask（浏览器扩展 / 手机）
- 或者自己生成（见第三章 3.5）

**注意网络**：USDC 在以太坊主网、Arbitrum、Base、Polygon 都有，转错链钱会卡住。

---

# 第六章 实战流程

从"找到一个悬赏"到"钱到账"，完整走一遍。

## 步骤

1. **扫** —— 跑 `bounty_scan.py`，只看"好上手"那档
2. **筛** —— 按四条判断：有复现步骤吗？有人认领吗？钱怎么付？测试能跑吗？
3. **读** —— 把 issue 正文、相关代码、测试文件都读一遍
4. **复现** —— fork 下来，先把 bug 复现出来，确认自己理解对了
5. **改** —— 最小改动，不要顺手重构
6. **测** —— 跑全部测试，确认没破坏别的
7. **提 PR** —— 描述里写清楚：问题是什么、为什么这样改、怎么验证的
8. **等** —— 有的项目几小时，有的几周
9. **收钱** —— 见第五章

## PR 描述模板

```markdown
Fixes #<issue 号>

## Problem

<一句话说清 bug 是什么>

<贴复现代码或命令>

<说明后果，尤其是"不报错但结果错"这种情况>

## Change

<改了哪几个文件，每个改了什么>

## Verification

<贴测试命令和结果>
```

**关键**：写清楚"为什么这个 bug 隐蔽"。比如"不抛异常，只是少算了数据"——这种描述会让审核的人印象深。

---

# 第七章 常见问题

**Q: AI 能自动帮我赚钱吗？**
不能。所有"挂机躺赚"都是骗人的。真实模式只有一种：AI 干 80%，你干 20%（对接和交付）。

**Q: 为什么不能推荐币安 / PayPal？**
不是不能推荐，是要先确认对方能不能过 KYC。未成年、没银行卡的人用了会卡死在提现环节。

**Q: 开源悬赏真有人给钱吗？**
有。$20-500 的小额居多，几百到几千的也有。但**大部分标了 bounty 的 issue 其实没钱**，要筛。

**Q: 找到漏洞就一定能拿钱吗？**
不一定。可能判 out of scope（不在范围）、Informative（不算漏洞）、Duplicate（有人先报了）。**最少可能是 0。**

**Q: 多久能赚到第一笔？**
- 现金：当天
- 代做：一周内
- 开源悬赏：一个月内有可能
- 漏洞赏金：三个月起，可能一直没有

**Q: 要不要先买课程 / 加付费社群？**
不要。需要先付钱的，一律先怀疑。

---

# 第八章 骗局特征库

## 一眼假

- 收益具体到数字："日入 300"、"月入过万"、"稳赚不亏"
- 先晒别人的收入截图（截图可以 P）
- "名额有限"、"今天最后一天"（制造紧迫）
- 要你拉人（多级返佣）
- "内部渠道"、"灰色"、"擦边"、"不用实名"
- 客服只肯私聊，不公开流程
- **要先垫钱的，一律是骗子**

## 半真半假（更难识别）

- **真的平台 + 夸张的收入预期**：平台是真的，但"月入过万"是幸存者偏差
- **真的项目 + 收费培训**：项目真实存在，但收费教你的东西网上免费
- **真的漏洞赏金 + 卖号**：账号真实，但可能是盗号或会被找回

## 遇到"不用实名又能收钱"的说法

**直接判定为骗局或灰色。** 全球所有持牌金融机构都受反洗钱法规约束，没有例外。

---

# 第十章 薅羊毛与新人福利

这一类钱不多，但**门槛最低、当天能到账**，适合"现在就要几块钱"的场景。

先划清一条线，后面所有内容都在线内：

| 做法 | 性质 |
|---|---|
| 一个真人一个账号，领平台给的新人福利 | **合法**，平台就是这么设计的 |
| 换设备/换号重复领同一平台的新人礼 | **违规**，违反用户协议，会封号 |
| 伪造身份、机器刷单、走脚本自动注册 | **违法**，可能担责 |

下面只讲第一类。

## 10.1 看内容换金币类

这类 App 的逻辑是：用现金激励换你的注意力和停留时长，再把你的时间卖给广告主。

| App | 形态 | 真实收益 | 提现门槛 |
|---|---|---|---|
| 悟空浏览器 | 看资讯/视频得金币 | 每天 0.3-3 元 | 通常 1-15 元起 |
| 番茄小说 / 番茄畅听 | 看小说听书得金币 | 每天 0.5-3 元 | 同上 |
| 趣头条类 | 看新闻得金币 | 每天 0.3-2 元 | 同上 |
| 抖音/快手极速版 | 看视频得金币 | 每天 0.3-2 元 | 同上 |

**真实情况**：

- 头三天给得多（新用户加成），之后断崖式下降
- 金币兑换比例通常是 10000:1 到 33000:1（一万金币换三毛到一块）
- **一天认真刷两小时，大约 2-5 元**
- 提现要实名，多数要绑手机号

**值不值**：如果目标是"凑十块钱充个会员"，两天能到。如果按小时算，时薪 1-2 元，比搬砖还低。

**坑**：

- 提现常设"满 X 元可提"的门槛，快满时收益骤降是常见设计
- 部分平台提现要绑银行卡
- 装完不用了记得删，这类 App 后台耗电、推广告

## 10.2 新用户首单优惠

平台为了拉新，第一单往往亏本卖。

| 平台类型 | 常见优惠 | 怎么用 |
|---|---|---|
| 外卖（美团/饿了么） | 新人立减 10-20 元 | 注册就送，第一单用掉 |
| 打车（滴滴/高德） | 新人券 10-30 元 | 同上 |
| 电商（拼多多/淘宝） | 新人专享价、0 元购 | 有些要邀请码 |
| 生鲜（叮咚/美团买菜） | 首单立减 | 新用户首单 |
| 咖啡茶饮 | 第二杯半价、新人券 | 小程序注册 |

**关键**：这些是**省钱**不是**赚钱**。但如果你本来就要花这笔钱，等于省了。

**怎么变成钱**：帮家里人代下单，他们给你现金。比如妈妈本来要买菜，你用新人券下单省 15 块，她把这 15 块给你。

## 10.3 免费试用期

正规软件和流媒体普遍给 7-30 天免费试用。

| 类型 | 例子 | 试用期 | 注意 |
|---|---|---|---|
| 流媒体 | Netflix、Spotify、Apple TV+ | 7-30 天 | 到期自动扣费，必须提前取消 |
| 设计工具 | Canva Pro、Figma | 30 天 | 同上 |
| AI 工具 | 各种 AI 写作/绘图 | 7-14 天 | 同上 |
| 云服务 | 各家云厂商 | 试用额度 | 要绑卡 |

**正确用法**：试用期内把要做的事做完，**到期前手动取消**。

**必须做的**：设个日历提醒。忘了取消 = 自动扣一整月甚至一年。

**别做的**：不要为了"再白嫖一次"换号重开，那是违约。

## 10.4 问卷与调研

| 平台 | 单价 | 门槛 |
|---|---|---|
| 见数 | 0.5-20 元/份 | 微信提现 |
| 集思吧 / 赚点 | 攒金币换现金 | 满 10 元提 |
| 腾讯问卷（有奖调研） | 几元 | 抽中才有 |
| 国外：Prolific | $5-15/小时 | 要英文 |

**真实情况**：一份问卷 3-15 分钟，多数单价 1-5 元。**能筛人**——不符合目标人群的直接踢出来。

**时薪**：认真做 10-20 元/小时，比看广告强。

## 10.5 应用试玩

下载指定 App、玩几分钟、截图，给几毛到几块。

| 平台 | 单价 | 特点 |
|---|---|---|
| 各大手赚平台（众人帮等） | 0.3-3 元/个 | 满 1 元可提 |

**坑**：任务少、审核慢、有的要求连续登录几天。**别为了几块钱装一堆来路不明的 App**，那些 App 会读通讯录。

## 10.6 银行与支付新户礼

这类金额最大，但都要实名。

| 类型 | 常见礼 | 门槛 |
|---|---|---|
| 银行新户开卡 | 50-200 元立减金/礼品 | 身份证 + 网点 |
| 云闪付新用户 | 10-50 元券包 | 实名 |
| 信用卡首刷 | 100-300 元礼品 | 18 岁 + 征信 |
| 数字人民币试点 | 红包 20-200 元 | 试点城市 |

**未成年做不了**。成年后这是性价比最高的一类——开个卡拿 100 块，十分钟的事。

## 10.7 返利与比价

买东西前先过一道返利平台，能返 1-20%。

- 淘宝/京东的官方返利（淘宝联盟、京东联盟）
- 第三方返利 App

**这是省钱，不是赚钱**。但如果你本来要买，返的钱就是白得的。

## 10.8 这类"赚法"的现实

把话说明白：

| 项目 | 实际情况 |
|---|---|
| 时薪 | 1-5 元（看广告类）、10-20 元（问卷类） |
| 一个月能攒 | 30-100 元（每天花 1-2 小时） |
| 个人信息成本 | 手机号、实名、部分要位置和通讯录权限 |
| 风险 | 平台改规则、提现门槛提高、账号被封 |

**适合**：短期凑个十块二十块，或者本来就要花的钱省下来。
**不适合**：当收入来源。**时薪比任何正经活都低。**

## 10.9 一条底线

**一个真人一个账号，领平台主动给的新人福利——这是合法的，平台预算里就有这笔钱。**

超过这条线（换号重领、伪造信息、脚本批量注册）就不只是"聪明"，是违约甚至违法，账号封了不冤，严重的会担责。

遇到"教你批量薅羊毛""羊毛群带你上车"的，基本都是骗子——他们赚的是你的群费和个人信息。

---

# 第十一章 输出格式

给用户回答时，只给这几行，不铺垫、不鼓励、不写"前景广阔"：

```text
能赚：[金额范围，多久]
要什么：[前置条件]
最大的坑：[一句话]
```

多条路线用表格，一条一行：

| 路子 | 能赚 | 要什么 | 坑 |
|---|---|---|---|
| PPT 代做 | 50-120/份，一周内 | 会排版 | 客户要自己找 |
| GitHub 悬赏 | $20-500，一个月内 | GitHub 账号 | 大部分没钱，要筛 |

**禁止**：

- 不要写"建议你试试"
- 不要写"这个方向很有前景"
- 不要用"最少能拿 $X"（不确定就说不确定）
- 不要拿"别人月入过万"当论据
