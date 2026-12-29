# PROMPTS.md · Copy-Paste Prompts for Your AI Coding Agent

**English** | [简体中文 Prompts (PROMPTS.zh-CN.md)](PROMPTS.zh-CN.md)

No custom migration scripts needed. Open this repository in **Claude Code, Codex, Cursor, Antigravity, or Windsurf**, copy any prompt below (replace the bracketed `[...]` placeholders with your name and local folder path), and let your agent execute against `AGENTS.md` + `verify_release.py`.

---

## Prompt 1: Cold-Start Personalization (Scan My Vault & Design My Taxonomy)

> Best for Day 1: Your agent inspects your existing notes read-only, sets your personal signature in the top-left corner, and tailors `_data/catalog.json` around what you actually write about.

```text
Please read AGENTS.md in the root of this repository first to understand the 4-source architecture and schema contract.

I want to set my personal signature in the top-left corner to "[Your Name]" (defaultLocale: "en") and initialize my vault:
1. Scan my existing notes folder READ-ONLY at `[e.g. ~/Documents/ObsidianVault or ~/Downloads/NotionExport]` (do NOT modify any files in that source directory) and summarize my real topic distribution.
2. Propose a tailored `_data/catalog.json` with 4–6 root domains and 4–5 concise second-level tags (<= 18 chars each, with `keywords`) that match my actual body of work.
3. Once I approve the taxonomy, update `kb.config.json` and `_data/catalog.json`, then run `python3 _scripts/init_kb.py --name "[Your Name]" --lang en --clean-demo` to wipe the starter demo data and pass `verify_release.py`.
```

---

## Prompt 2: Bulk Migrate Long-Form Notes (Obsidian / Notion / Bear / Logseq / Markdown)

> Converts hundreds of historical Markdown notes, attachments, and `[[wikilinks]]` into `L0–L3` timeline bars while preserving true creation dates.

```text
Following Section 3.1 and Section 4 of AGENTS.md strictly, migrate my historical notes from `[e.g. ~/Documents/ObsidianVault]` into this repository:

1. Keep my source directory 100% READ-ONLY. Skip `.obsidian`, `.trash`, empty stubs, and daily template placeholders.
2. Preserve true historical dates (`YYYY-MM-DD`): extract from existing YAML (`date` / `created`), Notion `Created:` headers, filename dates, or original filesystem timestamps (`mtime` / `birthtime`). NEVER stamp historical notes with today's date.
3. Normalize syntax & images:
   - Convert Obsidian `![[image.png]]` and Notion relative images (stripping 32-char UUID suffixes and URL encoding) into compressed WebP files in `site/assets/` via `_scripts/upload_assets.py`.
   - Convert `[[wikilinks]]` between migrated notes into standard relative Markdown links so bidirectional link activity scores are preserved.
4. Add valid YAML frontmatter (`title`, `topic`, `type`, `depth`, `date`, `tags`) mapped to `_data/catalog.json`. Grade `L0–L3` honestly (`L3` only for real shipped postmortems, benchmarks, or field-tested work).
5. Show me a 10-note sample preview (title, inferred date, domain, tags, depth) first; once approved, run the full migration followed by `build_site.py`, `refresh_indexes.py`, and `verify_release.py` until `[VERIFY PASS]`.
```

---

## Prompt 3: Import Fleeting Thoughts & Highlights (Apple Notes / Flomo ZIP / Kindle)

> Populates the bottom `Quick Memos` continuous stream from short timestamped fragments.

```text
Read Section 3.2 of AGENTS.md for the `flomo/flomo_笔记.md` stream contract.

My short notes / highlights export is located at `[e.g. ~/Downloads/apple-notes-export or ~/Downloads/kindle-clippings.txt or flomo.zip]`.
Write and run a one-off parser that:
1. Extracts each entry's original timestamp (`## YYYY-MM-DD HH:MM`) and `#Tag` (inferring a concise `#Tag` if missing), and merges them in reverse-chronological order into `flomo/flomo_笔记.md`.
2. Converts any local image attachments to WebP via `_scripts/upload_assets.py`.
3. Runs `python3 _scripts/build_site.py && python3 _scripts/verify_release.py` to confirm `[VERIFY PASS]`.
```

---

## Prompt 4: Import Passive Reading Signals (Readwise CSV / Raindrop / Browser Bookmarks)

> Plots external articles and bookmarks onto the lower-track `Signals` ticks so you can compare passive consumption against your own `L0–L3` synthesis.

```text
Read Section 3.3 of AGENTS.md for the `_data/signals_snapshot.json.gz` schema contract.

I have an export of saved articles/highlights at `[e.g. ~/Downloads/readwise-export.csv or ~/Downloads/bookmarks.html]`.
Convert these items into `_data/signals_snapshot.json.gz`:
1. Extract title, saved date (`YYYY-MM-DD`), source channel (e.g. `Readwise`, `Bookmark`, `RSS`), URL, and highlight quote (`evidences[].quote`).
2. Map each item to 1–2 valid second-level `tag_ids` from `_data/catalog.json`.
3. Write the gzipped snapshot and run `python3 _scripts/build_site.py && python3 _scripts/verify_release.py` to confirm `[VERIFY PASS]`.
```
