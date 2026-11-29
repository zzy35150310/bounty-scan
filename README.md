# bounty-scan

**[中文文档](README.zh-CN.md)**

Find GitHub issues that actually pay, sorted by how hard they are.

## The problem

Open bounties on GitHub are easy to find and painful to read. Twenty per page, nineteen of them are WASM memory layout, WGSL shader precision, or compiler codegen. You scroll for half an hour and nothing is within reach.

This script pulls every open issue carrying a bounty label and sorts them into three buckets, throwing the hard stuff to the bottom:

- **easy** — docs, i18n, CSS, tests, small refactors
- **normal** — ordinary application code
- **hard** — compilers, cryptography, consensus, ZKP, SIMD

One more thing it surfaced while I was building it: **many issues tagged `bounty` have no money attached at all.** People use the label as a plain tag. That is why `--any` exists — it lists those too, marked `amount unknown`, so you see the whole picture instead of a filtered lie.

## Install

Requires [GitHub CLI](https://cli.github.com/), authenticated once:

```bash
gh auth login
```

Python 3.9+. No third-party packages.

## Usage

```bash
python3 bounty_scan.py                    # $50 and up
python3 bounty_scan.py --min 20           # lower the bar
python3 bounty_scan.py --any              # include issues with no stated amount
python3 bounty_scan.py --all              # include the hard ones
python3 bounty_scan.py --md report.md     # write a markdown report too
```

## Output

Real run, `--any --limit 30`:

```
开始扫，门槛 $50+

  标签 bounty：30 条
  标签 💎 Bounty：30 条

[好上手] 金额未知    2026-11-27  hanzoai/docs
           [Intern] Copy-paste audit of Getting Started, Self-Hosting,
           Mobile, Desktop & OSS Onboarding guides
           (属于 guide 类)
           https://github.com/hanzoai/docs/issues/26

[好上手] 金额未知    2026-11-28  odiseo159-beep/mergit-demo
           Add formatDeadline: 1796447642 → "Dec 5, 2026, 05:14 UTC"
           (属于 format 类)
           https://github.com/odiseo159-beep/mergit-demo/issues/62

[很硬　] $225       2026-11-27  IES-BoilerRoom/wasm-component-canonical-abi
           Verify zero-reallocation UTF-8 frame lifting
           (涉及 wasm)
           https://github.com/IES-BoilerRoom/wasm-component-canonical-abi/issues/2

────────────────────────────────────────
共 2 条，好上手 1 条
```

## Before you start

Four checks, in order:

1. **Does the issue have reproduction steps?** No steps means the author has not thought it through. Skip.
2. **Is anyone already on it?** A claimed issue or an open PR means walk away.
3. **How is the money paid?** Algora, Polar, or the maintainer directly — all normal. If it is unclear, ask in the issue before writing code.
4. **Does the test suite pass on a clean fork?** `pytest` or `npm test` green first. Otherwise you cannot tell your bug from theirs.

Watch for repo names containing `e2e-verify`, `demo`, or `test`. Those are pipelines testing the bounty flow itself; the money is usually not real.

---

# Appendix: the money chain nobody explains

Finding the work is the easy part. Two harder questions follow: **can you actually do it**, and **can you actually get paid**. Collected from doing it, mostly the hard way.

## 1. Where the work comes from

### Paid by platforms, rules public

| Type | Where | Who can join | Time to cash |
|---|---|---|---|
| Open source bounties | [Algora](https://algora.io/bounties), [Polar](https://polar.sh), GitHub `bounty` label | Anyone with a GitHub account | 1 week – 1 month |
| Bug bounties | [HackerOne](https://hackerone.com), [Immunefi](https://immunefi.com), [Bugcrowd](https://bugcrowd.com) | Mostly 18+ with KYC | 2 weeks – 2 months |
| Creator revenue share | Game UGC platforms, video platforms | A product people use | 1 – 3 months |
| Data annotation | Vendor crowd platforms | Usually ID verification | Same day – 1 week |

Open source bounties are the only category with **no age gate, no ID check, no upfront cost** — a GitHub account is the whole requirement.

### Paid by clients, one to one

You do the work, the client pays you. Most reliable, but you have to find them.

- Deliverables: slide decks, resumes, editing, layout, translation
- Technical: fixing computers, small tools, scripts, scrapers
- Teaching: tutoring, coaching, software walkthroughs

No account verification needed. Cash or a direct transfer.

### Paid by traffic

Build an audience, monetize with ads or commerce. Three to six months before anything, low hit rate. Not for money you need soon.

## 2. Getting the money in

This is the part that stops people. **Collecting is harder than earning.**

### Local currency, direct

| Method | Requires | Catch |
|---|---|---|
| WeChat Pay balance | Real-name verification (ID + liveness) | 16+ to self-verify |
| Alipay balance | Same | Same |
| Bank card | Own ID, branch visit | Under 16 needs a guardian |
| A guardian's account | Their cooperation | Money lands with them first |
| Cash | Nothing | In person only |

If you are under 16 without a bank card, **guardian account or cash are the only options**. That is regulation, not a technicality.

### Foreign currency, cross-border

Every rail here runs KYC. The chain:

**Step 1 — a receiving account**

| Service | Signup | Catch |
|---|---|---|
| [PayPal](https://www.paypal.com) | Email works, **withdrawal needs a linked card and ID** | Unverified balances get frozen easily; terms require 18+ worldwide |
| [Wise](https://wise.com) | ID + proof of address | Limited availability in some regions |
| Bank wire (SWIFT) | Own bank account | $15–30 in fees, 3–7 business days |

**Step 2 — the platform pays out**

HackerOne and Immunefi pay via PayPal, bank wire (Currencycloud), or USDC/BTC to a wallet.

**Step 3 — converting crypto**

| Route | Requires | Risk |
|---|---|---|
| Centralized exchange (Binance, OKX) | 18+ KYC, ID, liveness | Underage accounts get banned |
| Decentralized exchange (Uniswap and friends) | Nothing | **Swaps coins only — cannot produce fiat** |
| Over-the-counter with a stranger | Nothing | Fake payment screenshots, tainted funds, frozen accounts |

The one honest summary: **the wallet address is the only step free of identity checks. The moment you want local currency, you enter the regulated system, and no number of hops changes that** — every intermediary is a licensed institution under the same AML rules.

## 3. Setting up a crypto wallet

A wallet is just a keypair. No identity involved.

**Option A — an app**

- [Trust Wallet](https://trustwallet.com) — mobile, creates a 12-word recovery phrase
- [MetaMask](https://metamask.io) — browser extension or mobile, the Ethereum standard

Install, create a new wallet, **write the 12 words on paper**, store it away from the device.

**Option B — generate it yourself**

```bash
pip install eth-account
```

```python
from eth_account import Account
Account.enable_unaudited_hdwallet_features()
acct, mnemonic = Account.create_with_mnemonic(num_words=12)
print("phrase :", mnemonic)
print("address:", acct.address)
```

**The recovery phrase is the money.** Whoever reads it can move everything. Lose it and it is gone — there is no support desk. Never screenshot it, never store it on the phone, never send it to anyone, including an AI assistant.

**Mind the network.** USDC exists on Ethereum mainnet, Arbitrum, Base, and Polygon. Sending on the wrong chain strands the funds.

---

## 4. Tools worth knowing

All verified live; star counts read at the time of writing.

### Browser automation

| Project | Stars | What it does |
|---|---|---|
| [microsoft/playwright](https://github.com/microsoft/playwright) | 101k | The standard. Multi-browser, auto-waiting, a11y snapshots |
| [browser-use/browser-use](https://github.com/browser-use/browser-use) | 122k | Lets an LLM drive a browser in plain language |
| [browserbase/stagehand](https://github.com/browserbase/stagehand) | 26k | AI-native browser SDK, TypeScript |
| [unclecode/crawl4ai](https://github.com/unclecode/crawl4ai) | 88k | Crawler tuned for LLM input, pages to clean markdown |
| [Kaliiiiiiiiii-Vinyzu/patchright](https://github.com/Kaliiiiiiiiii-Vinyzu/patchright) | 5.3k | **Patched Playwright** — survives Cloudflare and fingerprinting checks |
| [daijro/camoufox](https://github.com/daijro/camoufox) | 14k | Anti-detect Firefox, heavier fingerprint spoofing |

The last two matter more than they look. Stock automation dies at Cloudflare within minutes; these are built to not.

### Agents

| Project | Stars | What it does |
|---|---|---|
| [All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands) | 95k | Open source software engineer agent |
| [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | 92k | Reference MCP servers for wiring tools into models |

### Security

| Project | Use |
|---|---|
| [swisskyrepo/PayloadsAllTheThings](https://github.com/swisskyrepo/PayloadsAllTheThings) | Web payload reference |
| [projectdiscovery/nuclei](https://github.com/projectdiscovery/nuclei) | Template-driven vulnerability scanning |
| [projectdiscovery/subfinder](https://github.com/projectdiscovery/subfinder) | Subdomain enumeration |
| [OJ/gobuster](https://github.com/OJ/gobuster) | Directory brute forcing |

---

## 5. Six ways AI actually earns

Bounties are one path, slow and uncertain. AI can do far more than write code. Ordered by how fast money appears.

First, the thing every "passive income" pitch hides: **AI does not earn anything on its own.** The only real model is **AI does 80% of the work, you do the remaining 20% — the client contact and the delivery.** The money comes from a client or a platform, never from the model.

### 1. Content production (fastest — same day)

Clients: students, small shops, office workers. The ask is always "make me something presentable."

| Deliverable | Typical price | AI does | You do |
|---|---|---|---|
| Slide deck | $10–40 | Draft, layout, imagery | Clarify requirements, revise until accepted |
| Resume rewrite | $5–15 | Rewording, structure | Judge fit against the role |
| Marketing copy | $3–15 per piece | Bulk first drafts | Pick the usable ones, fix the voice |
| Images / posters | $2–8 each | Generate | Select, adjust |

Cost to start: zero. Free tiers are enough; the client cannot tell what tool you used.

**Delivery speed and willingness to revise drive repeat business, not skill.** Two people of equal quality — the one who ships in 24 hours gets the referrals.

### 2. Small coding jobs

Clients want "something that runs," not elegant code.

| Job | Typical price |
|---|---|
| Script (batch rename, format conversion) | $10–50 |
| Scraper (price monitoring, data collection) | $15–80 |
| Simple mini-app | $50–200 |
| Spreadsheet automation | $15–80 |

The requirement is being able to state the problem clearly. AI writes it; you verify it runs.

### 3. Automation for small businesses

The most overlooked market. **Every small shop owner, admin, and bookkeeper has hours of weekly repetition.**

- Renaming a hundred files by hand → one script
- Manually consolidating sales sheets → automatic rollup
- Posting the same update to five groups daily → scheduled job
- Typing paper forms into a computer → OCR plus batch processing

Price by time saved: $15–80 per job.

**How to find them:** ask anyone who runs a shop or does admin work, "what do you retype every day?" The list writes itself.

### 4. Data annotation and RLHF

Model labs need humans to rank outputs. Steady demand.

| Platform | Rate | Language |
|---|---|---|
| [Outlier](https://outlier.ai) | $15–25/hr | English |
| [DataAnnotation](https://dataannotation.tech) | $20+/hr | English |

This trades hours for money with no leverage. Fine as a bridge, not as a plan.

### 5. Ship a small product

Highest ceiling, longest road. UGC game platforms with revenue share, small utilities, browser extensions, open source plus sponsorship.

Most of them get no users. But the build cost with AI is near zero, so the expected value of trying five is different from before.

### 6. Teach the tools

Far more people cannot use AI than you think, and they pay.

- One-on-one: $10–50/hr
- Setting up tools for someone and showing them how to prompt: $15–50
- Small group session: $70–300

You do not need to be an expert. You need to be ahead of the person paying.

---

### 7. Freelance platforms abroad

[Fiverr](https://www.fiverr.com) and [Upwork](https://www.upwork.com) are where the same work sells for 5–10x the local price, because the buyer's cost of living is different.

| What | Typical price | Note |
|---|---|---|
| Logo / simple brand kit | $20–80 | AI generates variants, you curate |
| Short video edit | $30–150 | AI cuts and captions, you keep rhythm |
| Voice-over | $10–50 per 100 words | AI voice, you fix pronunciation |
| Data cleanup in a spreadsheet | $20–100 | |
| Translation, EN↔CN | $0.03–0.10 per word | AI drafts, you correct nuance |

The barrier is not skill, it is **the proposal**. Most gigs are won or lost before any work is shown. AI writes a customized proposal per listing in two minutes; that is the actual unlock.

Payout needs PayPal or a bank account, which means 18+ effectively.

### 8. Video and audio production

Short-form video is the highest-volume demand in this category right now.

- Cutting long recordings into clips: AI transcribes and finds the good parts, you judge what is worth posting
- Subtitles in multiple languages: AI does 95%, you fix the terms that matter
- Product videos for small shops: script, voice, edit
- Podcast cleanup: noise removal, filler-word cutting

Price per finished minute: $5–30. A small shop that needs ten clips a month is a repeating client, which matters more than any single job.

### 9. Technical writing

Every project with an API needs documentation and almost none of them want to write it.

| Deliverable | Price |
|---|---|
| README rewrite | $30–100 |
| API reference cleanup | $100–400 |
| Tutorial / getting-started guide | $80–300 |
| Changelog and release notes, ongoing | $50–200/month |

AI drafts from the source code; you verify every example actually runs. **That verification is the whole value** — generated docs that do not work are worse than none, and clients learn that fast.

### 10. Small AI products

Not a startup — a tool that solves one narrow thing.

- A browser extension for one repetitive web task
- A small app that turns a spreadsheet into charts
- A chat interface wired to a specific document set
- Automation scripts sold as a package

Distribution is the hard part, not building. Pick a place where your buyers already gather and build for that place specifically.

### 11. E-commerce support

Small sellers drown in the parts that are not selling.

- Product listings: titles, bullets, descriptions in the platform's style
- Main images: AI background removal and compositing
- Review analysis: cluster what buyers complain about
- Competitor monitoring: scrape and diff prices weekly

Charge per SKU batch: $30–150. Sellers measure everything in conversion rate, so show a before and after.

### 12. Game mods and assets

If you can build games, the modding scene pays in small consistent amounts.

- Texture and model replacements for existing games
- Level or map packs
- Asset packs sold on marketplaces
- Commissioned character art for other creators

Small amounts, high volume, and the buyers are peers who accept informal payment.

---

### Three things that are actually true

**AI creates no demand; it lowers the cost of delivery.** Nobody pays because you have a model. They pay because their problem disappeared.

**The competition is delivery, not technique.** More people can prompt every month. Very few ship same-day, revise without arguing, and do not vanish. That beats clever prompting every time.

**Take the deposit first.** Fifty percent up front is standard practice, not distrust — it protects both sides. Clients who refuse any deposit and clients who pay only on completion will both cost you.

---

## License

MIT
