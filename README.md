# Personal Cognitive Timeline — Plain Markdown, Zero Database, Agent-Native

**English** | [简体中文](README.zh-CN.md) | **[Live Interactive Demo →](https://yehyehsidelab.github.io/werden/)**

Not another SaaS note app or commercial brand—the top-left signature belongs exclusively to **your own name** (double-click `Alex` in the demo to customize it inline, or set `ownerName` in `kb.config.json`). Underneath, there is **no proprietary database and no cloud lock-in**: 100% of your notes, quick memos, and reading signals live as **local UTF-8 Markdown and JSON**, compiled in one second into a zoomable **1:1 pixel D3 cognitive timeline**.

---

## Why a Timeline Instead of Folders or Backlink Graphs?

Folder trees hide *when* you thought about something. Backlink hairballs look impressive at 500 nodes and become unreadable at 1,000. Neither answers the question that actually matters in a personal review:

> **"Over the past two years, where did I merely consume 200 articles (`Signals`), and where did I actually synthesize field-tested judgment (`L2 / L3`) of my own?"**

```mermaid
flowchart LR
  subgraph S["Heterogeneous Raw Inputs"]
    S1["Long-form Vaults<br/>(Obsidian / Notion / Markdown)"]
    S2["Fleeting Thoughts<br/>(Apple Notes / Flomo / Kindle)"]
    S3["Active Research Questions<br/>(Hand-curated open problems)"]
    S4["Passive Reading Intake<br/>(Readwise / Bookmarks / RSS)"]
  end

  subgraph M["4 Plain-Text Sources in Git"]
    M1["① 01..05 Domain .md<br/>(YAML: type + depth L0-L3 + tags)"]
    M2["② flomo/flomo_笔记.md<br/>(## YYYY-MM-DD HH:MM stream)"]
    M3["③ flomo/当前思考的问题.md"]
    M4["④ _data/signals_snapshot.json.gz<br/>(Optional passive intake snapshot)"]
  end

  subgraph V["Visual Encoding (build_site.py)"]
    V1["Upper Track Solid Bars<br/>Height = L0→L3 Depth · Dot ● = Top 5% Landmarks"]
    V2["Bottom Track Colored Stream<br/>Continuous Quick Memos timeline"]
    V3["Top-Right [Focus →] Drawer"]
    V4["Lower Track Fine Ticks |<br/>Instant 'Consumed vs. Synthesized' contrast"]
  end

  S1 --> M1 --> V1
  S2 --> M2 --> V2
  S3 --> M3 --> V3
  S4 --> M4 --> V4
```

### Core Design Choices

1. **Synthesis Depth (`L0 → L3`) Over Flat Folders**:
   - `L0` (*Raw Clip*) → `L1` (*Structured Summary of someone else's framework*) → `L2` (*Personal Thesis with explicit boundary conditions & counter-examples*) → `L3` (*Field-Tested Practice: shipped code, benchmarks, or real-world postmortems*).
   - Flip the top filter to **`L2+L3`** or **`L3`** to strip away shallow highlights and inspect durable thinking.
2. **Objective Activity Score (Zero Manual Rating)**:
   - At build time, `build_site.py` scores every `.md` file from **Git revision history + bidirectional internal links + synthesis depth + diagram/table density**, automatically marking the **Top 5% landmark essays (`●`)**.
3. **Try It Live in Browser (`+ Archive` Sandbox)**:
   - Open the **[Live Demo](https://yehyehsidelab.github.io/werden/)** and click **`+ Archive`**: test 1-click presets or drag-and-drop any `.md` file from your laptop. The client-side classifier infers its domain, tags, and `L0–L3` depth and plots a new bar onto the D3 timeline immediately (zero server upload).
4. **Cold-Start + Hybrid TF-IDF Auto-Classifier (`auto_classify.py`)**:
   - Works on Day 0 (0 notes) via bilingual lexicon anchors in `_data/catalog.json`, then automatically builds per-tag TF-IDF cosine centroids as your Markdown corpus grows.
5. **Plain-Text Diagrams & Automatic WebP Compression (`upload_assets.py`)**:
   - Native GFM tables and `mermaid` blocks render with automatic dark/light theme adaptation; local raster images compress cleanly into `site/assets/<sha16>.webp`.

---

## Agent-Native Onboarding (Migrate Obsidian / Notion / Readwise in Minutes)

Because the storage layer is plain Markdown + JSON, **you don't need brittle third-party migration plugins**. This repo ships with an explicit schema contract designed for AI coding agents (**Claude Code, Codex, Cursor, Antigravity, Windsurf**):

- **[AGENTS.md](AGENTS.md)**: Deterministic 4-source data contract, historical creation-date extraction rules (preventing agents from stamping 500 legacy notes with today's date), Obsidian `[[wikilink]]` & Notion UUID cleanup rules, and mandatory `verify_release.py` assertions.
- **[PROMPTS.md](PROMPTS.md)**: 4 copy-paste prompts:
  1. **Cold-Start Personalization**: Scan your existing notes (read-only), set your personal signature, and tailor `_data/catalog.json` to your real domains.
  2. **Bulk Markdown Vault Migration**: Convert Obsidian / Notion folders into `L0–L3` notes + WebP assets while preserving true historical dates and internal cross-links.
  3. **Quick Memos Ingestion**: Parse Apple Notes / Flomo ZIP / Kindle highlights into the bottom timestamped memo stream.
  4. **External Reading Signals**: Map Readwise CSVs or browser `bookmarks.html` onto lower-track `Signals` ticks.

### 3-Step Quick Start

> **Privacy Note**: GitHub forces forks of public repositories to remain public. Click **`Use this template → Create a new repository`** in the top-right corner of GitHub and choose **`Private`** so your personal notes and memos stay strictly yours.

1. **Create your private repository from this template** and clone it locally.
2. **Initialize your personal signature & wipe the simulated starter dataset** (or paste **Prompt 1** from **[PROMPTS.md](PROMPTS.md)** into your coding agent):
   ```bash
   python3 _scripts/init_kb.py --name "YourName" --lang en --clean-demo
   ```
3. **Write locally & publish for free**:
   - Run the local archiver server (supports drag-and-drop `.md` auto-tagging and `⌘+Enter` quick memos):
     ```bash
     python3 _scripts/desktop_server.py
     # Open http://127.0.0.1:8765
     ```
   - To deploy on GitHub Pages, go to **Settings → Pages → Source**, select **`GitHub Actions`**, and push—[.github/workflows/deploy-pages.yml](.github/workflows/deploy-pages.yml) compiles and publishes automatically on every `git push`.

---

## Repository Layout

```text
├── AGENTS.md                   # Schema contract & guardrails read automatically by coding agents
├── PROMPTS.md                  # 4 copy-paste prompts for Obsidian / Notion / Readwise migration
├── kb.config.json              # Personal signature (ownerName), defaultLocale (en|zh), asset mode
├── _data/
│   ├── catalog.json            # 2-level taxonomy (1–10 root domains × concise 2nd-level tags, EN/ZH)
│   └── signals_snapshot.json.gz# (Optional) external reading/bookmark signals snapshot
├── 01_* .. 05_*/               # Domain Markdown notes + auto-generated _index.md (ships with demo: true samples)
├── flomo/
│   ├── flomo_笔记.md            # ## YYYY-MM-DD HH:MM reverse-chronological quick memos stream
│   ├── notes/                  # Standalone short Markdown memos
│   └── 当前思考的问题.md         # Backing file for the top-bar [Focus →] drawer
└── _scripts/
    ├── init_kb.py              # Set signature, switch locale (--lang en|zh), wipe demo data (--clean-demo)
    ├── archive_note.py         # CLI auto-tagger & quick memo writer
    ├── auto_classify.py        # Bilingual (EN/ZH) lexicon + TF-IDF centroid classifier
    ├── upload_assets.py        # Compress local images to site/assets/<sha16>.webp
    ├── build_site.py           # Static compiler -> site/
    ├── desktop_server.py       # Local 127.0.0.1:8765 server & live archiver
    └── verify_release.py       # Deterministic schema & date integrity gate
```

## License

MIT License (code, scripts, UI template, and `demo: true` starter samples). When you create your own vault from this template, your personal Markdown writings and media remain 100% your own copyright. See [LICENSE](LICENSE).
