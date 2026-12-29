#!/usr/bin/env python3
"""Native English Simulated Corpus for Open-Source Community Demo (`demo: true` items only).

Provides authentic, idiomatic English titles, Markdown bodies (with GFM tables, Mermaid diagrams,
and internal cross-links), quick memos, reading signals, and current focus questions so English
visitors landing on `https://yehyehsidelab.github.io/werden/` experience a 100% native builder's
cognitive timeline—while automatically vanishing whenever a user runs `init_kb.py --clean-demo`.
"""
from __future__ import annotations

DEMO_QUESTIONS_EN_MD = """## Active Research Questions

> A manually curated list of long-horizon questions (click `Focus →` in the top bar anytime to audit where your attention goes).

1. **Plain-Text Cognitive Durability**: How can 5+ years of scattered fragments across Obsidian, Notion, Apple Notes, and Readwise live inside one plain-text Git timeline with zero database lock-in?
2. **Human vs. Agent Boundary**: Which parts of personal archiving should be delegated completely to deterministic scripts & coding agents (formatting, date extraction, WebP compression, TF-IDF tagging), and which judgments *must* be written by hand to form durable memory?
3. **Compounding from Signals to L3**: Looking at the domains with the highest reading intake over the past 12 months, where is the synthesis gap—and what concrete `L3` field-tested artifact should emerge next?
"""

DEMO_NOTES_EN: dict[str, tuple[str, str]] = {
    "01_思考与心智/决策复盘/日常判断日记_用事前验尸法减少乐观偏差.md": (
        "Decision Log: Running a 10-Minute Pre-Mortem to Beat Planning Fallacy",
        """## Why Post-Mortems Arrive Too Late
In solo and small-team builds, optimism bias hides dependencies until week three. Before committing to a timeline, assume **"It is 30 days from now and this project stalled—what killed it?"**

## Three Failure Modes Surface Repeatedly
| Failure Pattern | Early Warning Signal | Pre-Committed Mitigation |
|---|---|---|
| Scope creep disguised as polish | Adding UI toggles before data flow works | Freeze schema on Day 1; cut non-daily controls |
| Fragile external API assumptions | Unverified export formats or rate limits | Test against raw ugly fixture files first |
| Context-switching tax | Running >2 side experiments in parallel | Hard WIP limit of 1 main build + 1 weekend spike |

## Boundary Condition
Do not run pre-mortems on reversible 2-hour spikes—use them only when a commitment locks >2 weeks of calendar focus.""",
    ),
    "01_思考与心智/学习方法/从摘录L0到实战L3_防止收藏即学会的四级标尺.md": (
        "From L0 Clips to L3 Practice: A 4-Level Rubric Against the Collector's Fallacy",
        """## Bookmarking Is Not Understanding
Saving 500 articles creates an illusion of progress. Separating **passive intake (`Signals`)** from **four explicit synthesis depths (`L0–L3`)** forces honesty on the timeline:

```mermaid
flowchart LR
  S["External Signals<br/>(Readwise / RSS / Bookmarks)"] --> L0["L0 · Raw Clip<br/>Unprocessed highlight or snippet"]
  L0 --> L1["L1 · Structured Summary<br/>Author's framework mapped cleanly"]
  L1 --> L2["L2 · Personal Thesis<br/>Boundary conditions + counter-examples"]
  L2 --> L3["L3 · Field-Tested Practice<br/>Shipped code, benchmark, or real trade"]
```

## Operational Rule in This Vault
- Clicking **`L2+L3`** in the top bar immediately filters out summaries and highlights, revealing whether a quarter produced real original judgment or mere consumption.
- See also: [Interactive Tour: Growing Your Thinking on One Timeline](../../02_阅读与媒介/知识系统/使用指南_如何用这条时间轴安放你的个人思考.md).""",
    ),
    "01_思考与心智/学习方法/跨学科类比迁移的有效性与陷阱.md": (
        "Cross-Domain Analogies: Structural Isomorphism vs. Decorative Metaphor",
        """## When Analogies Clarify vs. Mislead
Borrowing concepts across disciplines (evolutionary biology, thermodynamics, option convexity) only works when the **underlying causal feedback loop** matches—not when two phenomena merely sound poetic together.

## Litmus Test Before Adopting a Mental Model
1. **Mechanism check**: Can you write down the conserved quantity or selection pressure on both sides?
2. **Falsifiability**: Where does the analogy break down? Writing down the exact breakdown boundary turns an `L1` summary into an `L2` tool.""",
    ),
    "01_思考与心智/心智模型/内在动机与正反馈颗粒度随记.md": (
        "Quick Note on Intrinsic Motivation & Feedback Loop Granularity",
        """Long-horizon goals fail when the shortest visible reward sits three months away. Shrinking the unit of visible completion—seeing a crisp new bar appear on your timeline the moment you finish an essay—turns consistency from willpower into immediate visual feedback.""",
    ),
    "01_思考与心智/心智模型/注意力残留效应读书笔记.md": (
        "Reading Notes on Attention Residue: Why Brief Slack Checks Wreck Afternoon Judgment",
        """## Core Mechanism (Sophie Leroy's Findings)
When switching from Task A to check a "two-minute" message, part of working memory remains stuck on the unresolved state of Task A for 15–25 minutes.

## Practical Implication
1. Four 30-minute gaps between meetings do **not** equal a 2-hour block of deep synthesis.
2. Batching asynchronous communication into two fixed windows preserves continuous cognitive context.""",
    ),
    "01_思考与心智/行为节律/晨间两小时无通知深度工作实验复盘.md": (
        "90-Day Experiment: Two Notification-Free Morning Hours Before Any Input",
        """## Protocol & Baseline
For 90 days, phone and chat stayed closed from 07:30 to 09:30—strictly reserved for writing `L2/L3` notes or core architecture before reading news or messages.

| Metric (30-Day Rolling) | Before Protocol | Days 61–90 |
|---|---|---|
| Finished `L2+L3` artifacts / month | 1.5 | 5.0 |
| Average time to reach flow state | ~35 min | <10 min |
| Unfinished draft abandonment rate | 62% | 18% |

## What Actually Broke (and Fixed It)
Willpower failed whenever the morning task wasn't chosen the night before. Leaving an open `.md` file with a 3-bullet outline at 22:00 eliminated morning startup friction.""",
    ),
    "02_阅读与媒介/信息可视化/时间密度与注意力偏科诊断.md": (
        "Diagnosing Attention Drift with a Multi-Track Cognitive Timeline",
        """## Folders Hide Time; Timelines Expose Drift
A folder tree looks equally full whether you wrote in it yesterday or three years ago. Plotting all five domains on a shared horizontal time axis reveals two truths at a glance:
- **Input-to-output asymmetry**: Lower-track `Signals` ticks vs. upper-track `L0–L3` bars immediately highlight topics where you read endlessly without synthesizing.
- **Seasonal phase shifts**: Zooming across 24 months shows how engineering sprints, reading seasons, and reflection periods naturally alternate.""",
    ),
    "02_阅读与媒介/写作表达/好文章的前三段结构拆解.md": (
        "Structural Breakdown: How Strong Non-Fiction Hooks Land a Real Question in 3 Paragraphs",
        """## Anatomy of an Opening That Respects the Reader
1. **Paragraph 1 (Concrete tension)**: Start with an observable anomaly or lived friction—never throat-clearing definitions.
2. **Paragraph 2 (Why conventional wisdom fails)**: Name the default assumption and show precisely where it breaks.
3. **Paragraph 3 (Earned thesis)**: State the structural claim the rest of the essay will test.""",
    ),
    "02_阅读与媒介/媒介观察/信息饮食减脂实验_退订八成碎片源后的三个月.md": (
        "Information Diet Cut: Three Months After Unsubscribing from 80% of Real-Time Feeds",
        """## What Happened After Dropping Algorithmic Feeds
Replaced real-time social streams with 12 curated RSS writers, quarterly books, and primary papers:
- Fear of "missing breaking news" vanished by week two—truly structural shifts surface across primary technical work repeatedly.
- Reading notes shifted noticeably from short reactive takes (`L0`) toward multi-source synthesis (`L2`).""",
    ),
    "02_阅读与媒介/知识系统/使用指南_如何用这条时间轴安放你的个人思考.md": (
        "Interactive Tour: How to Grow Your Personal Thinking on One Plain-Text Timeline",
        """This live instance runs on **simulated starter data** (`demo: true`, wipeable in one command after cloning). Try every core interaction right in your browser:

## 1. Try It Live in 30 Seconds
1. **Personalize the top-left signature**: Hover over `Alex` in the top-left corner and click `✎` (or double-click) to set your own name—no product branding, just your personal notebook.
2. **Click `+ Archive` in the top-right (Live Browser Sandbox)**:
   - No backend required: pick a 1-click preset (**`Project Postmortem (L3)` / `Personal Thesis (L2)` / `Book Synthesis (L1)`**) or drag-and-drop any `.md` file from your computer.
   - The in-browser classifier infers its **Domain, Tags, and `L0–L3` Depth**, plotting a new bar onto the D3 timeline immediately (you can even toggle *Hide built-in demo data* to see only your own entries).

## 2. How to Read the Visual Encoding

| Visual Channel | Underlying Plain-Text Data | How to Use It in Reviews |
|---|---|---|
| **Upper solid bars** | Your own Markdown notes (bar height = `L0 → L3` synthesis depth) | Switch to `L2+L3` to strip away raw clips and inspect durable insights |
| **Top dot `●` on a bar** | Top 5% landmark notes (auto-scored via Git revisions + backlinks + depth) | Spot cornerstone essays across each season |
| **Lower fine ticks `|`** | External reading signals (Readwise / bookmarks / RSS) | Compare *how much you consumed* against *what you truly synthesized* |
| **Bottom colored stream** | Timestamped quick memos (`flomo/flomo_笔记.md`) | Capture fleeting observations before they mature into essays |

## 3. Make It Your Private Vault
Click **`Use this template`** on GitHub to create a **Private** repository, open it in **Claude Code, Cursor, Codex, or Antigravity**, and paste a prompt from `PROMPTS.md`. Your agent will read `AGENTS.md` and migrate your Obsidian, Notion, or Readwise exports automatically.

Related: [From L0 Clips to L3 Practice](../../01_思考与心智/学习方法/从摘录L0到实战L3_防止收藏即学会的四级标尺.md) · [Agent-Driven Vault Migration](../../03_创造与工程/Agent实践/用AI_Agent接管历史笔记清洗与冷启动定制.md)""",
    ),
    "02_阅读与媒介/知识系统/纯文本长寿原则_为什么本地Markdown比云端私有格式多活十年.md": (
        "The Plain-Text Longevity Principle: Why Local Markdown Outlives Proprietary Cloud Silos",
        """## Ten-Year Survivability Test
Proprietary note apps pivot pricing, sunset APIs, or trap graphs behind custom databases every 4–5 years. UTF-8 Markdown files inside a standard Git repository remain greppable, diffable, and readable by both humans and future AI agents decades from now.

## Architecture Choice
Separate **storage** (plain `.md` files + compressed WebP assets) from **view** (`build_site.py` compiling a zero-dependency static HTML/D3 bundle). If you ever outgrow the UI, your underlying corpus suffers zero migration loss.""",
    ),
    "02_阅读与媒介/语言与模型/轻量词表锚点与TF_IDF质心混合检索笔记.md": (
        "Hybrid Auto-Tagging: Combining Cold-Start Lexicon Anchors with TF-IDF Centroids",
        """## Solving Day-0 Cold Start Without Heavy Embeddings
Running a 1GB embedding model locally just to tag personal notes adds unnecessary friction. Blending **catalog keyword anchors** (which work at 0 notes) with **per-tag TF-IDF cosine centroids** (which sharpen automatically as your vault grows past 30+ notes) delivers sub-50ms deterministic classification offline.""",
    ),
    "03_创造与工程/Agent实践/用AI_Agent接管历史笔记清洗与冷启动定制.md": (
        "Agent-Native Onboarding: Why Schema Contracts Beat Brittle Migration Scripts",
        """## Why Traditional Note Importers Always Break
Every person's Obsidian or Notion export has slightly different YAML keys, folder quirks, UUID suffixes, and broken image paths. Hardcoded converters fail on edge cases.

```mermaid
flowchart LR
  Raw["Messy Legacy Exports<br/>(Obsidian / Notion / Readwise / ZIP)"] --> Agent["Your Coding Agent<br/>reads AGENTS.md contract"]
  Agent --> Clean["Normalized .md + WebP<br/>(Preserving true historical dates)"]
  Clean --> Gate["verify_release.py<br/>Deterministic schema gate"]
```

## The `AGENTS.md` + `verify_release.py` Pattern
Give the coding agent **flexibility in parsing** messy inputs, paired with a **strict deterministic verifier (`verify_release.py`)** on the output schema (`YYYY-MM-DD` historical date preservation, valid `L0–L3` enum, valid `catalog.json` tag IDs, zero broken bodies).""",
    ),
    "03_创造与工程/Agent实践/确定性门禁在智能体自动化流水线中的作用.md": (
        "Deterministic Guardrails in AI Agent Pipelines: Assertions Over Prompt Begging",
        """## Stop Saying 'Please Be Careful' in Prompts
Repeating *"please double-check all dates and tag IDs"* in a system prompt still leaves a 3–5% silent drift rate across 300 files. Writing an 80-line `verify_release.py` script that exits non-zero with an exact line-level error turns agent self-correction into a closed deterministic loop.""",
    ),
    "03_创造与工程/产品设计/界面减法原则_删掉一切不需要每日决策的开关.md": (
        "Interface Subtraction: Delete Every Toggle That Isn't a Daily Cognitive Decision",
        """## Visual Noise Kills Review Habits
Dashboards fail when chrome outweighs data. Keeping a strict 5-size typographic scale (`12/13/14/15/18px`), a single `32px` control bar rhythm, and 1:1 true-pixel D3 SVG rendering ensures that your eye lands immediately on temporal clusters and gaps—never on decorative widgets.""",
    ),
    "03_创造与工程/工程实践/静态编译与GitHub_Pages零运维托管备忘.md": (
        "Zero-Ops Static Compilation & GitHub Pages Deployment Reference",
        """## Build & Verification Pipeline
```bash
python3 _scripts/upload_assets.py   # Compress local images to site/assets/<sha16>.webp
python3 _scripts/build_site.py      # Compile Markdown + signals into static D3 bundle
python3 _scripts/refresh_indexes.py # Refresh per-domain _index.md tables
python3 _scripts/verify_release.py  # Enforce schema & date invariants
```
With `.github/workflows/deploy-pages.yml` enabled, every `git push` builds and publishes in under 25 seconds with zero servers or databases to maintain.""",
    ),
    "03_创造与工程/独立项目/周末造物复盘_三百行脚本搭建个人书签全文检索器.md": (
        "Weekend Build Postmortem: A 300-Line Local Full-Text Bookmark Indexer",
        """## Constraint: Ship a Closed Loop by Sunday Evening
Built a single-file Python + SQLite FTS5 fetcher that snapshots bookmarked technical essays into local plain text and exports lightweight metadata to `_data/signals_snapshot.json.gz`.

## Lessons Learned
1. Stripping boilerplate DOM via readability heuristics cut index size by 84%.
2. Surfacing saved bookmarks as lower-track `Signals` right beneath personal `L0–L3` notes turned a dead bookmark graveyard into active writing prompts.""",
    ),
    "03_创造与工程/硬件造物/桌面照明色温与显示器反射改造小记.md": (
        "Desk Ergonomics Note: Asymmetric Monitor Light Bar & Matte Reflection Control",
        """Switched overhead glare for a 4000K high-CRI asymmetric light bar plus dark bias lighting behind the display. Evening eye fatigue during long reading sessions dropped noticeably.""",
    ),
    "04_商业与决策/商业拆解/小而美独立工具产品的定价与自然留存拆解.md": (
        "Small-Giant Indie Software: Pricing Honesty and Data-Portability Moats",
        """## Counter-Intuitive Retention Driver
Studying durable 2-to-5-person software tools reveals a shared trait: **effortless export**. Tools that let users export clean Markdown/JSON anytime inspire higher upfront trust and multi-year word-of-mouth retention than tools relying on format lock-in.""",
    ),
    "04_商业与决策/宏观观察/技术基础设施普及期的成本下降曲线观察.md": (
        "Infrastructure Deflation Curves: Inference Cost Drops and Application Lag",
        """## Historical Parallel
When compute or bandwidth drops 10x per year, the first wave merely ports old workflows faster; the second wave—typically 18–24 months later—invents native workflows that were previously unthinkable (like assigning an AI agent to clean and index ten years of personal archives locally).""",
    ),
    "04_商业与决策/组织协作/异步文档优先的小团队协作契约.md": (
        "Async-First Team Contract: Cutting Meetings to Once a Week for a 5-Person Team",
        """## Written RFCs Over Status Calls
1. Any architectural decision starts as a 1-page Markdown note stating **Context, Options Considered, Trade-off, and Proposed Default**.
2. Synchronous calls are reserved strictly for high-ambiguity trade-offs after everyone has read the doc—protecting uninterrupted 4-hour maker blocks daily.""",
    ),
    "04_商业与决策/行业笔记/线下精品零售门店坪效与复购实地观察.md": (
        "Field Notes: Neighborhood Specialty Coffee Throughput & Repeat-Visit Economics",
        """Observed morning queue bottlenecks across three 35m² neighborhood roasters: profitability hinged less on average ticket upsells and far more on sub-90-second workflow layout and weekday commuter habit density within a 400m radius.""",
    ),
    "04_商业与决策/配置与风控/不对称决策检查清单速查.md": (
        "5-Question Asymmetric Decision Checklist",
        """1. **Capped downside**: If this goes completely wrong, is the maximum loss bounded and non-ruinous?
2. **Convex upside**: Does success compound into reusable code, reputation, or proprietary insight?
3. **Reversibility**: Is this a two-way door (decide in 10 minutes) or a one-way door (sleep on it + run pre-mortem)?
4. **Opportunity cost**: What active project gets paused to fund this attention?
5. **Kill criteria**: What concrete signal at Day 30 tells me to stop?""",
    ),
    "04_商业与决策/配置与风控/年度个人精力与资源配置复盘_杠铃策略的日常应用.md": (
        "Annual Attention & Resource Review: Applying a Barbell Strategy to Craft and Exploration",
        """## Avoiding the Fragile Middle
Allocated 80% of weekly hours to dependable, compounding core craft and 20% to high-upside, low-cost weekend experiments—eliminating lukewarm commitments that drain calendar bandwidth without asymmetric upside.

| Allocation Bucket | Time Share | Expected Output on Timeline |
|---|---|---|
| Core compounding craft | 80% | Deep `L2/L3` architecture & field postmortems |
| Exploratory spikes | 20% | Fast prototypes, cross-domain reading, new tools |
| Lukewarm obligations | 0% (actively pruned) | Zero—declined upfront |""",
    ),
    "05_生活与博物/历史阅读/作物传播与早期城市贸易网络读书札记.md": (
        "Reading Notes: Crop Migrations, Monsoon Routes, and Early Maritime Trade Networks",
        """Tracing how drought-tolerant and high-calorie crops traveled across monsoon corridors shows how ecological constraints quietly shaped settlement density, tax structures, and urban craft specialization centuries before modern industry.""",
    ),
    "05_生活与博物/哲学漫思/慢变量与快时代_关于时间尺度的随笔.md": (
        "Slow Variables in an Accelerated Era: Why Faster Tools Demand Slower Synthesis",
        """## Speed of Generation vs. Speed of Understanding
When drafting text becomes instantaneous, raw word count loses all signal value. What remains scarce is **lived verification over time**—having held a question for two years, tested an idea against reality, and recorded where your own earlier thesis turned out wrong.""",
    ),
    "05_生活与博物/审美漫游/美术馆自然采光与展陈动线空间笔记.md": (
        "Architecture Fieldnote: North-Facing Sawtooth Skylights & Pacing in Museum Galleries",
        """Diffused northern daylight paired with dog-leg room transitions resets visual fatigue between galleries—an architectural equivalent of white space and typographic hierarchy on a dense data canvas.""",
    ),
    "05_生活与博物/生活器物/冬日雨夜观影与散文随记.md": (
        "Rainy Winter Evening: Cinema & Essay Jottings",
        """Rewatched a slow long-take film on a rainy Sunday night; unhurried ambient sound carries spatial memory far better than expository dialogue.""",
    ),
    "05_生活与博物/生活器物/手冲咖啡浅烘豆研磨度与三段式萃取实测表.md": (
        "Pour-Over Calibration Log: Light-Roast Washed Ethiopian Grind & 3-Pour Extraction Table",
        """## Controlled Variables (15g Dose · 1:16 Ratio · 93°C)
| Trial | Burr Clicks | Total Drawdown | Tasting Notes & Balance |
|---|---|---|---|
| #1 | 20 clicks | 2:05 | Bright bergamot florals, slightly thin mid-palate |
| #2 | 18 clicks | 2:24 | Sweet peach clarity, clean tea-like finish (optimal) |
| #3 | 16 clicks | 2:52 | Muted acidity, dry astringency on cooldown |

Locking bloom at 45g for 35s + two concentric pours gave the highest repeatability across mornings.""",
    ),
    "05_生活与博物/行旅记录/秋日山脊线二十公里单日徒步与装备减重复盘.md": (
        "22km Autumn Ridgeline Day-Hike & Sub-4.5kg Pack Weight Review",
        """## Route & Layering Notes
1,150m cumulative elevation gain under crisp 8°C ridge winds. Cutting redundant backup layers down to merino base + wind shell + 240g down mid-layer kept pack weight at 4.3kg including 1.8L water, leaving knees fresh on the final descent.""",
    ),
}

DEMO_FLOMO_EN: list[tuple[str, str]] = [
    ("Reflection", "A personal notebook doesn't need a commercial brand in the top-left corner—double-click 'Alex' to put your own name there, or click '+ Archive' to test instant browser auto-tagging."),
    ("Reading", "Good taxonomies are never invented upfront on a whiteboard; they emerge naturally after reviewing 50 real notes side by side."),
    ("Reflection", "Whenever a note tool demands five manual metadata dropdowns before you can write, people stop writing. Let scripts classify; save human energy for judgment."),
    ("Daily", "Six-kilometer dusk walk around the lake in crisp autumn wind—untangled an API boundary bug that felt stuck all afternoon."),
    ("Reflection", "Separating L1 (summarizing someone else's framework) from L2 (stating where it breaks) is the sharpest antidote to the collector's fallacy."),
    ("Daily", "Dialed water temp down to 91°C on a natural-process roast; tropical sweetness came through without harshness."),
    ("Reading", "Tufte's first rule of graphics: 'Compared to what?' Putting all five domains on one shared timeline exposes blind spots instantly."),
    ("Reflection", "Weekend project rule #1: ship a working end-to-end loop by Sunday night, no matter how small the scope."),
    ("Daily", "Two straight weeks of 30 minutes plain-text drafting before touching my phone—mental clarity feels night and day."),
    ("Reading", "The most durable indie tools make exporting your data effortless; confidence beats lock-in every time."),
    ("Reflection", "Async writing doesn't just save meeting hours—it protects uninterrupted 3-hour blocks where hard problems actually get solved."),
    ("Daily", "Visited a small architectural sketch exhibition after the rain; pencil proportion studies feel more alive than photorealistic renders."),
    ("Reflection", "Removed two header buttons I clicked less than twice a year. The whole canvas immediately breathed."),
    ("Reading", "Under high uncertainty, capping the cost of a single experiment matters far more than predicting which bet wins."),
    ("Daily", "Donated a box of books untouched for three years; open shelf space made me pick up a monograph the same night."),
    ("Reflection", "An 80-line deterministic verifier that fails in 0.3s beats ten paragraphs of 'please be careful' in an agent prompt."),
    ("Reading", "Walkable city blocks almost always change storefront rhythm every 8–12 meters at eye level."),
    ("Reflection", "Risk #3 from Monday's 10-minute pre-mortem showed up during integration today—having the fallback ready saved a full day."),
    ("Daily", "Swapped cold overhead LEDs for warm 4000K task lighting; late-evening reading feels noticeably calmer."),
    ("Reading", "Stocks are the memory of a system: reputation and understanding both lag daily flow metrics by months."),
    ("Reflection", "Capping WIP at 1 main build + 1 weekend experiment cut cycle time in half."),
    ("Daily", "First frost on the ridge trail this morning; silence at 1,400m resets a noisy week faster than anything else."),
    ("Reading", "Plain text + Git is the closest thing digital thought has to acid-free archival paper."),
    ("Reflection", "Added bidirectional Markdown links between three older essays; seeing them cluster on the timeline surfaced a thesis I hadn't noticed."),
    ("Daily", "Brewed a washed Kenyan at 1:16—clean blackcurrant acidity as it cooled."),
    ("Reading", "When infrastructure cost drops 10x, wait for the workflows that looked 'wastefully thorough' two years ago."),
    ("Reflection", "If an insight has no counter-example or boundary condition written down yet, label it L1 and keep testing."),
    ("Daily", "Quiet rainy evening re-reading old travel fieldnotes from two autumns ago."),
    ("Reading", "Clear writing is upstream of clear product interfaces—fuzzy prose always turns into cluttered modals."),
    ("Reflection", "Reviewing 24 months on one horizontal canvas makes you far calmer about noisy single weeks."),
]

SIGNAL_CHANNELS_EN = ["Readwise", "Hacker News", "ArXiv", "Substack", "RSS Essay"]

SIGNAL_TEMPLATES_EN = [
    ("Empirical field notes & case studies on {tag}", "Saved reference on {tag}: {defn}"),
    ("Structural trade-offs and practitioner lessons in {tag}", "Benchmarking external perspectives across {tag}."),
    ("Long-form synthesis: rethinking {tag} from first principles", "Curated background signal for {tag} ({defn})"),
    (" primary paper & discussion thread on {tag}", "High-signal reading queued under {tag}."),
]
