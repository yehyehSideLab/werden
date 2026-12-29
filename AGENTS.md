# AGENTS.md · Architecture & Data Conversion Contract (For AI Coding Agents)

**English** | [简体中文](AGENTS.zh-CN.md)

When a user asks you to migrate their existing notes (Obsidian, Notion, Apple Notes, Bear, Logseq, Flomo, Readwise, browser bookmarks, or raw Markdown folders) into this repository—or customize their personal taxonomy—**read this entire contract first**, normalize all inputs into the 4 plain-text targets below, and run the deterministic verification gate after every batch.

---

## 1. System Architecture

This repository is a **zero-database, local-first, plain-text (Markdown + JSON) cognitive timeline**. All heterogeneous sources normalize into **4 plain-text artifacts**, compiled by `python3 _scripts/build_site.py` into a static `site/` bundle:

| Target Artifact | Repo Path | Suitable Raw Inputs | Visual Channel on Timeline |
|---|---|---|---|
| **① Domain Notes** | `01_xxx/<subfolder>/*.md` (roots defined in `_data/catalog.json`) | Obsidian / Notion / Logseq / Bear / local `.md` essays & postmortems | **Upper-track solid bars** on each domain row (bar height = `L0–L3` depth; dot `●` = Top 5% activity landmarks) + Library cards |
| **② Quick Memos Stream** | `flomo/flomo_笔记.md` (reverse-chronological stream) or `flomo/notes/*.md` | Apple Notes snippets / Flomo HTML+ZIP export / Kindle short notes / fleeting thoughts | **Bottom-track colored ticks** (`Quick Memos` / `Flomo 随手记`) |
| **③ Current Focus** | `flomo/当前思考的问题.md` | User's active long-horizon research questions | Top-right **`Focus →`** slide-over drawer |
| **④ External Signals (Optional)** | `_data/signals_snapshot.json.gz` (Gzipped UTF-8 JSON) | Readwise CSV/JSON / Raindrop / browser `bookmarks.html` / RSS highlights | **Lower-track fine ticks (`|`)** under each domain row—contrasting passive reading intake against original `L0–L3` output |

---

## 2. Configuration & Two-Level Taxonomy Contract

### 2.1 Personal Signature & Locale (`kb.config.json`)
- `ownerName`: The user's personal name or handle (e.g. `"Alex"`), displayed in the top-left header slot (also editable inline in the UI), page title, and PWA manifest. Avoid commercial/productized brand copy.
- `defaultLocale`: `"en"` (English UI) or `"zh"` (Chinese UI). Users can toggle `EN / 中文` live in the top header anytime.
- `githubRepo`: `"username/repo"` for `GitHub Source ↗` / `Edit ↗` links in the reader drawer (set `""` if not hosted on GitHub to hide those links automatically).
- `assets.mode`: Defaults to `"local"` (compresses local images into `site/assets/<sha16>.webp` with zero cloud setup). Set to `"gcs"` only when the user explicitly configures a Google Cloud Storage bucket.

### 2.2 Two-Level Taxonomy (`_data/catalog.json`)
- **Level-1 Root Domains (`depth: 1`)**: Supports `1–10` root domains:
  ```json
  {
    "id": "kb.01",
    "depth": 1,
    "parent_id": null,
    "code": "01",
    "folder": "01_Mind_and_Cognition",
    "name": "Mind & Cognition",
    "name_en": "Mind & Cognition",
    "short_en": "01 Mind",
    "definition": "One-sentence scope boundary for this domain."
  }
  ```
- **Level-2 Leaf Tags (`depth: 2`)**: Attach `3–6` leaf tags per root domain. **Hard length constraint**: `name` / `name_en` must be **`2–22` ASCII characters** (or `2–8` CJK characters) so D3 subtrack labels stay crisp and single-line:
  ```json
  {
    "id": "kb.01.judgment",
    "depth": 2,
    "parent_id": "kb.01",
    "name": "Judgment",
    "name_en": "Judgment",
    "subfolder": "Decision_Logs",
    "definition": "Probabilistic thinking, pre-mortems, and bias calibration.",
    "keywords": ["judgment", "decision", "premortem", "bias", "bayesian"]
  }
  ```

---

## 3. Exact Conversion Rules for AI Agents

### 3.1 Migrating ① Domain Notes
Every `.md` file inside a root domain folder MUST start with valid YAML frontmatter:

```yaml
---
title: "Note Title"
topic: "Mind & Cognition"     # Matches parent root domain name
type: concept                 # Enum: reading | practice | concept | thought | reference
depth: L2                     # Enum: L0 | L1 | L2 | L3
date: "2024-08-15"            # YYYY-MM-DD (NEVER stamp legacy notes with today's import date!)
tags: ["Judgment", "Routines"] # 1–3 tags matching depth=2 `name` or `name_en` in _data/catalog.json
---
```

- **`depth` (`L0–L3`) Synthesis Rubric** (do NOT blindly label everything `L3`):
  - `L0`: Unprocessed raw clips, highlights, link lists, or <100-word jottings.
  - `L1`: Structured summary/breakdown of a book, paper, or someone else's framework.
  - `L2`: Contains the author's own thesis, boundary conditions, counter-examples, or cross-domain synthesis.
  - `L3`: Field-tested original work (shipped project postmortems, empirical benchmarks, original design specs, live trading reviews).
- **Historical Date Preservation (CRITICAL GUARDRAIL)**:
  - A timeline visualization is ruined if 300 historical notes all get stamped with today's migration date. Extract true historical `YYYY-MM-DD` in strict priority order:
    1. Existing frontmatter (`date`, `created`, `created_at`, `published`, `updated`);
    2. Notion top `Created:` metadata lines or date prefixes in filenames (`2023-05-12-foo.md`);
    3. Original filesystem creation/modification timestamp (`st_birthtime` / `st_mtime`) or earliest Git commit date.
- **Syntax & Asset Normalization**:
  - **Treat the user's source export folder as 100% READ-ONLY**. Write converted files into this repository.
  - **Obsidian Wikilinks**: Convert `![[image.png|400]]` to standard Markdown `![](relative/path.png)` and run `python3 _scripts/upload_assets.py` to compress into `site/assets/<sha16>.webp`. Convert `[[Target Note|Alias]]` into standard relative Markdown links `[Alias](../subfolder/Target Note.md)` (`build_site.py` parses internal links into the note's objective activity score!).
  - **Notion Exports**: Strip trailing 32-char hex UUIDs from filenames/folders (`Product Strategy a1b2c3d4...md` → `Product Strategy.md`), URL-decode paths, and convert top property lines into YAML frontmatter.

### 3.2 Migrating ② Quick Memos (`flomo/flomo_笔记.md`)
Single reverse-chronological Markdown file using `## YYYY-MM-DD HH:MM` headings (newest at top):

```markdown
# Quick Memos

## 2025-11-03 21:40

#Reflection First quick memo paragraph. Supports lists, inline code, and compressed images `![](assets/xxxx.webp)`.

## 2025-10-19 09:15

#Reading Second quick memo paragraph.
```

### 3.3 Migrating ④ External Reading Signals (`_data/signals_snapshot.json.gz`, Optional)
For passive bookmarks/highlights (Readwise, Raindrop, browser `bookmarks.html`, RSS), write gzipped UTF-8 JSON to `_data/signals_snapshot.json.gz`:

```json
{
  "generated_at": "2026-12-29",
  "signals": [
    {
      "id": "sig-0001",
      "title": "Saved Article or Paper Title",
      "date": "2025-06-18",
      "channel": "Readwise",
      "basis": "partial_text",
      "url": "https://example.com/article",
      "archive_url": "",
      "path": "",
      "tag_ids": ["kb.03.agents"],
      "evidences": [
        {
          "tag_id": "kb.03.agents",
          "quote": "Highlighted passage from the source (may be empty string)",
          "reason": "One-line takeaway or reason for saving"
        }
      ]
    }
  ]
}
```
Every ID in `tag_ids` MUST exist as a `depth: 2` tag `id` in `_data/catalog.json`.

---

## 4. Mandatory Verification Gate After Every Change

After initializing (`python3 _scripts/init_kb.py --name "<User>" --lang en --clean-demo`), updating `_data/catalog.json`, or importing notes, **you MUST run all four commands below and confirm zero errors**:

```bash
python3 _scripts/upload_assets.py
python3 _scripts/build_site.py
python3 _scripts/refresh_indexes.py
python3 _scripts/verify_release.py
```

`[VERIFY PASS]` confirms all frontmatter enums, `YYYY-MM-DD` dates, tag references, compiled bodies, and static D3 assets are 100% valid.
