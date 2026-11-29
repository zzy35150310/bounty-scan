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

---

# 附：网上赚钱的完整链路

脚本只是帮你找到"有钱赚的活儿"。真正的难点在后面两件事：**怎么把活干成**、**怎么把钱收进来**。下面把这两条链路摊开讲。

## 一、活儿从哪来

### A 类：钱从平台出，规则公开

平台自己掏钱买你的劳动或成果，流程写在明面上，不用求人。

| 类型 | 具体在哪 | 门槛 | 见钱周期 |
|---|---|---|---|
| 开源悬赏 | [Algora](https://algora.io/bounties)、[Polar](https://polar.sh)、GitHub `bounty` 标签 | 会写代码 | 1 周 - 1 个月 |
| 漏洞赏金 | [HackerOne](https://hackerone.com)、[Immunefi](https://immunefi.com)、[Bugcrowd](https://bugcrowd.com)、[补天](https://www.butian.net) | 多数要 18 岁实名 | 2 周 - 2 个月 |
| 内容分成 | 创游世界作者分成、B站创作激励、公众号流量主 | 作品要有人看 | 1 - 3 个月 |
| 数据标注 | 各家大厂众包平台 | 实名 | 当天到一周 |

**这几类里，开源悬赏是唯一"不用成年、不用实名、不用本金"的**——只要 GitHub 账号，而 GitHub 注册只要邮箱。

### B 类：钱从客户出，一对一

你干活，客户直接付你。**这类最实际，但需要自己找客户。**

- 代做：PPT、简历、剪辑、排版、翻译
- 技术：修电脑、装系统、帮人做小工具
- 教学：辅导、陪练、教软件
- 线下：遛狗、跑腿、看孩子、搬东西

**这类不需要任何账号认证**，微信转账或现金就完事。缺点是收入不稳定，得自己开口找人。

### C 类：钱从流量出

做内容攒粉丝，靠广告或带货。周期 3-6 个月起，成功率低，不适合急用钱。

---

## 二、钱怎么收进来

这一节是真正的坎。**收钱比赚钱难**，尤其在国内。

### 1. 人民币，直接到账

| 方式 | 要什么 | 限制 |
|---|---|---|
| 微信零钱 | 微信实名（身份证 + 人脸，16 岁以上可自助完成） | 未满 16 岁不能开通 |
| 支付宝余额 | 支付宝实名（同上） | 同上 |
| 银行卡 | 本人身份证 + 银行开户 | 未满 16 岁要监护人陪同 |
| **父母微信/支付宝代收** | 父母配合 | 钱进他们账上，得再转给你 |
| **现金** | 什么都不用 | 只能线下，学生之间最常用 |

**结论**：没成年、没银行卡的情况下，只有"父母代收"和"现金"两条路。这是法规问题，不是技术问题。

### 2. 美元，跨境进国内

这条路每一环都要过 KYC（身份核验），把流程列清楚：

**第一步：注册收款工具**

| 工具 | 注册要什么 | 缺点 |
|---|---|---|
| [PayPal](https://www.paypal.com) | 邮箱可先注册，**提现前必须绑卡 + 身份验证** | 未验证账户余额容易被冻结；全球协议都写 18 岁以上 |
| [万里汇 WorldFirst](https://www.worldfirst.com.cn) | 身份证 + 商户资质 | 只收电商货款（亚马逊、eBay），不收赏金 |
| [Wise](https://wise.com) | 身份证 + 地址证明 | 国内开户限制多 |
| 银行电汇（SWIFT） | 本人银行卡 + 接收行信息 | 手续费 $15-30，3-7 个工作日 |

**第二步：平台打款**

HackerOne、Immunefi 这些平台的付款方式：

- **PayPal** —— 最常用
- **银行电汇（Currencycloud）** —— 直接进银行卡
- **USDC / BTC 加密货币** —— 打进钱包地址

**第三步：变现**

加密货币到手之后，要变成人民币：

| 方式 | 要什么 | 风险 |
|---|---|---|
| 中心化交易所（币安、欧易、Gate） | 18 岁 KYC + 身份证 + 人脸 | 未成年注册违反协议，账号会封 |
| 去中心化交易所（Uniswap 等） | 不用实名 | **只能币换币，换不出人民币** |
| 场外交易（找人买你的币） | 可选 | 假付款截图、黑钱冻卡，新手最容易被骗 |

**核心事实**：能绕开实名的只有"钱包地址"这一段。**一旦想变成人民币，必然进入实名体系**，转几道都一样——每一家都是持牌机构，受同一套反洗钱法规约束。

### 3. 加密钱包怎么弄

钱包本身不需要任何身份——它就是一串密钥。两种用法：

**A. 用现成 App（推荐新手）**

- [Trust Wallet](https://trustwallet.com) —— 手机装，创建钱包后给你 12 个单词（助记词）
- [MetaMask](https://metamask.io) —— 浏览器扩展或手机 App，以太坊生态最通用

流程：装 App → 创建新钱包 → **把 12 个助记词抄在纸上** → 收好

**B. 自己生成（适合放进脚本里）**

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

**助记词 = 钱本身。** 谁拿到谁就能转走，丢了永远找不回，没有客服。别截图、别存手机、别发给任何人（包括帮你干活的 AI）。

**收钱时注意网络**：USDC 在以太坊主网、Arbitrum、Base、Polygon 都有，转账时选对网络。选错了链，钱会卡住。

---

## 三、优秀的开源工具（都验证过）

### 浏览器自动化

| 项目 | 星数 | 干什么 |
|---|---|---|
| [microsoft/playwright](https://github.com/microsoft/playwright) | 101k | 微软出品，浏览器自动化的事实标准 |
| [browser-use/browser-use](https://github.com/browser-use/browser-use) | 122k | 让 AI 直接操作浏览器，说人话就行 |
| [browserbase/stagehand](https://github.com/browserbase/stagehand) | 26k | AI 原生浏览器 SDK，TypeScript |
| [unclecode/crawl4ai](https://github.com/unclecode/crawl4ai) | 88k | 专为 LLM 优化的爬虫，网页转干净 markdown |
| [Kaliiiiiiiiii-Vinyzu/patchright](https://github.com/Kaliiiiiiiiii-Vinyzu/patchright) | 5.3k | **反检测版 Playwright**，绕 Cloudflare 和指纹识别 |
| [daijro/camoufox](https://github.com/daijro/camoufox) | 14k | 反检测 Firefox，指纹伪装更彻底 |

**反检测那两个是真的有用**。普通自动化在 Cloudflare 前面基本活不下来，这两个是专门改过指纹的。

### Agent 框架

| 项目 | 星数 | 干什么 |
|---|---|---|
| [All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands) | 95k | 开源 AI 软件工程师，能自己写代码改 bug |
| [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | 92k | MCP 官方服务器合集，接各种外部工具 |

### 安全 / 漏洞

| 项目 | 干什么 |
|---|---|
| [swisskyrepo/PayloadsAllTheThings](https://github.com/swisskyrepo/PayloadsAllTheThings) | Web 漏洞 payload 大全，做赏金必备 |
| [projectdiscovery/nuclei](https://github.com/projectdiscovery/nuclei) | 模板化漏洞扫描，几千个现成模板 |
| [projectdiscovery/subfinder](https://github.com/projectdiscovery/subfinder) | 子域枚举 |
| [OJ/gobuster](https://github.com/OJ/gobuster) | 目录爆破 |

---

## 四、判断该不该做

脚本只管筛，做之前自己过一遍：

1. **看复现步骤**。issue 正文里没写怎么复现的，跳过——作者自己都没想清楚。
2. **看评论区**。已经有人认领或者开了 PR 的，别抢。
3. **确认钱怎么付**。Algora、Polar、项目方直接转账，都是正常的；说不清渠道的先在 issue 里问一句。
4. **先跑通测试再动代码**。fork 下来，`pytest` 或 `npm test` 能过，才有资格改。

## 五、骗局长什么样

见到这些立刻走：

- 收益承诺具体到数字（"日入 300"、"月入过万"）
- 先晒别人的收入截图
- 强调"名额有限"、"今天最后一天"
- 要你拉人（多级返佣）
- 用"内部渠道"、"灰色"、"擦边"这种词
- 客服只肯私聊，不公开说明流程
- **要先垫钱的，一律是骗子**

## 六、注意

- 有些仓库名带 `e2e-verify`、`demo`、`test`，那是验证赏金流程用的，钱可能不是真的
- 金额是从标题里正则抠出来的，可能有误，以 issue 正文为准
- 这个脚本只读 GitHub 公开 API，不需要 token 也能跑（有 `gh` 登录速度更快）
- 本文里的收款渠道信息写于 2026 年 11 月，政策会变，动手前自己去官网核对

## 环境

Python 3.9+，只用标准库加 `gh` 命令行。

## License

MIT
