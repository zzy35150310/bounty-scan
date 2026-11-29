---
name: money-hunting
description: 用户想赚钱、找活干、缺钱时用。先问清年龄与收款能力再给方案，不要推荐走不通的路。内含可抓取的数据源（GitHub/Algora/Immunefi/RemoteOK）、可调用的工具仓库（crawl4ai/playwright/patchright/nuclei）、平台清单与悬赏扫描脚本。When the user wants to earn money, find gigs, or is short on cash: ask age and payout ability first, then pick a path that actually works, and never suggest KYC-gated platforms to someone who cannot pass them.
---

# 找赚钱机会

配套脚本：同仓库的 `bounty_scan.py`

## 什么时候触发

用户说"想赚钱"、"有没有能赚钱的"、"帮我找点活干"，或者抱怨缺钱、要给某个服务续费。

**先别给方案。** 先问三件事，否则给的建议一定是错的：

1. **多大** —— 18 岁是道硬门槛，KYC 过不了什么都白搭
2. **能不能收款** —— 有没有银行卡、微信/支付宝能不能用
3. **多久要见钱** —— 今天、这周，还是能等一个月

## 路线选择

| 条件 | 能走的路 |
|---|---|
| 未成年 + 没银行卡 | 只有：给认识的人干活收现金、父母代收 |
| 未成年 + 微信能用 | 加一条：接单收微信转账 |
| 18 岁以上 + 能实名 | 全部打开 |
| 有跨境收款能力 | 加：HackerOne、Immunefi、Fiverr、Upwork |

**不要给走不通的建议。** 用户说了没银行卡，就别推荐 PayPal、币安、万里汇。

---

# 一、数据源（AI 可以直接抓）

## GitHub 悬赏

```bash
# 这就是 bounty_scan.py 干的事，核心是这几条命令
gh search issues --label bounty --state open --limit 60 \
  --json title,body,url,repository,createdAt,labels

# 其他值得扫的标签
gh search issues --label "good first issue" --state open --limit 50 --json title,url
gh search issues --label "help wanted" --state open --limit 50 --json title,url
gh search issues --label "💎 Bounty" --state open --json title,url
gh search issues --label "💰 Bounty" --state open --json title,url
```

**注意**：`bounty` 标签被滥用严重，大量仓库拿它当普通标签，根本不挂钱。真带金额的要看正文。

## 其他悬赏平台

| 平台 | 地址 | 接口情况 | 付款方式 |
|---|---|---|---|
| **Algora** | https://algora.io/bounties | 页面是 SPA，需渲染后抓 | 平台托管，USDC/银行 |
| **Polar** | https://polar.sh | 有公开 API | Stripe |
| **HackerOne** | https://hackerone.com/opportunities/all/search | 有公开 GraphQL（需登录） | PayPal / 电汇 / 币 |
| **Immunefi** | https://immunefi.com/bug-bounty/ | 项目数据在页面源码里，`kyc` 字段可直接解析 | USDC |
| **Bugcrowd** | https://bugcrowd.com/programs | | PayPal |
| **补天** | https://www.butian.net | | 积分换京东卡 |
| **漏洞盒子** | https://www.vulbox.com | | 现金到银行卡 |

**Immunefi 的关键用法**：项目列表页源码里每个项目带 `"kyc": true|false` 和 `"maxBounty"`，正则抠出来就能筛出免 KYC 的。152 个项目里大约 62 个是 `kyc: false`。**还要看提交费**——有的项目收 75 credits（约 $75），判无效不退。

## 远程工作板

| 站点 | 地址 | 特点 |
|---|---|---|
| We Work Remotely | https://weworkremotely.com | 有 RSS |
| Remote OK | https://remoteok.com/api | **有免费 JSON API** |
| Remotive | https://remotive.com/api/remote-jobs | **有免费 JSON API** |
| Hacker News | `https://news.ycombinator.com` 搜 "Ask HN: Who is hiring" | 每月一帖，直接回复联系 |

## 自由职业平台

| 平台 | 地址 | 结算 | 门槛 |
|---|---|---|---|
| Fiverr | https://www.fiverr.com | PayPal / 银行 | 18 岁 |
| Upwork | https://www.upwork.com | 同上 | 18 岁 |
| 猪八戒 | https://www.zbj.com | 支付宝 | 实名 |
| 一品威客 | https://www.epwk.com | 支付宝 | 实名 |

---

# 二、工具仓库（AI 能直接调）

## 抓数据

| 仓库 | 星 | 用途 |
|---|---|---|
| [unclecode/crawl4ai](https://github.com/unclecode/crawl4ai) | 88k | 网页转干净 markdown，专为喂 LLM |
| [projectdiscovery/httpx](https://github.com/projectdiscovery/httpx) | — | 批量探活、取标题、抓指纹 |
| [scrapy/scrapy](https://github.com/scrapy/scrapy) | — | 大规模爬虫框架 |
| [lexiforest/curl_cffi](https://github.com/lexiforest/curl_cffi) | — | 伪装 TLS 指纹的 HTTP 客户端，绕过基础反爬 |

## 操作浏览器

| 仓库 | 星 | 用途 |
|---|---|---|
| [microsoft/playwright](https://github.com/microsoft/playwright) | 101k | 标准自动化，多浏览器、自动等待 |
| [Kaliiiiiiiiii-Vinyzu/patchright](https://github.com/Kaliiiiiiiiii-Vinyzu/patchright) | 5.3k | **反检测版 Playwright**，能过 Cloudflare |
| [daijro/camoufox](https://github.com/daijro/camoufox) | 14k | 反检测 Firefox，指纹伪装更彻底 |
| [browser-use/browser-use](https://github.com/browser-use/browser-use) | 122k | 让 LLM 用自然语言操作浏览器 |
| [browserbase/stagehand](https://github.com/browserbase/stagehand) | 26k | AI 原生浏览器 SDK（TypeScript） |

## Agent 与自动化

| 仓库 | 星 | 用途 |
|---|---|---|
| [All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands) | 95k | 开源软件工程师 agent |
| [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | 92k | MCP 官方服务器合集 |
| [n8n-io/n8n](https://github.com/n8n-io/n8n) | — | 可视化工作流自动化，接各种 SaaS |

## 安全（做赏金用）

| 仓库 | 用途 |
|---|---|
| [swisskyrepo/PayloadsAllTheThings](https://github.com/swisskyrepo/PayloadsAllTheThings) | payload 大全 |
| [projectdiscovery/nuclei](https://github.com/projectdiscovery/nuclei) | 模板化漏洞扫描 |
| [projectdiscovery/subfinder](https://github.com/projectdiscovery/subfinder) | 子域枚举 |
| [OJ/gobuster](https://github.com/OJ/gobuster) | 目录爆破 |
| [s0md3v/Arjun](https://github.com/s0md3v/Arjun) | HTTP 参数发现 |

## 加密货币钱包

```bash
pip install eth-account
```

```python
from eth_account import Account
Account.enable_unaudited_hdwallet_features()
acct, mnemonic = Account.create_with_mnemonic(num_words=12)
print(mnemonic, acct.address)
```

---

# 三、命令速查

```bash
# 扫 GitHub 悬赏
python3 bounty_scan.py --min 30 --md /tmp/r.md
python3 bounty_scan.py --any --limit 60    # 连没标金额的一起看

# 抓 RemoteOK 的远程岗位
curl -s https://remoteok.com/api | python3 -m json.tool | head -50

# 抓 Remotive
curl -s "https://remotive.com/api/remote-jobs?limit=20"

# 批量探活（拿域名列表）
cat hosts.txt | httpx -title -status-code -silent

# 页面转 markdown（喂给模型分析）
crawl4ai --url https://example.com --output md
```

---

# 四、判断一条悬赏值不值得做

1. **正文有没有复现步骤** —— 没有 = 作者自己没想清楚，跳过
2. **评论区有没有人认领** —— 有人开了 PR 就别抢
3. **赏金怎么付** —— Algora / Polar / 项目方直付正常；说不清的先在 issue 里问
4. **仓库名带 `e2e-verify`、`demo`、`test`** —— 那是测赏金流程的，钱多半是假的
5. **先跑通测试再动代码** —— `pytest` / `npm test` 绿了才有资格改

---

# 五、三条硬规矩

1. 要先付钱吗？要 → 毙
2. 有年龄限制吗？过不了 → 毙
3. 说不清谁付钱？ → 毙

## 骗局特征

走开就对了：

- 收益具体到数字（"日入 300"）
- 先晒别人收入截图
- "名额有限"、"今天最后一天"
- 要你拉人（多级返佣）
- "内部渠道"、"灰色"、"擦边"
- 客服只肯私聊，不公开流程
- **要先垫钱的，一律是骗子**

---

# 六、不要做的事

- 不要给"AI 自动挂机赚钱"的方案，不存在
- 不要推荐要先垫钱的项目
- 不要用"最少能拿 $X"这种说法——不确定就说不确定
- 不要在没确认支付能力前，讲跨境收款流程
- 不要拿"别人月入过万"当论据

---

# 七、输出格式

只给三行，不铺垫、不鼓励：

```text
能赚：[多少，多久]
要什么：[前置条件]
最大的坑：[一句话]
```

多条路线列成表格，一条一行。
