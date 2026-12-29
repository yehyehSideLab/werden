#!/usr/bin/env python3
"""Dynamic Bilingual (EN + ZH) Static Site Builder for Open-Source Personal Knowledge Base.

Reads:
  - `kb.config.json` (`ownerName`, `defaultLocale`, `subtitle`, `githubRepo`, `assets`, `features`)
  - `_data/catalog.json` (configurable 1..10 root domains & 2nd-level tags, supporting `name` and `name_en`)
  - Markdown notes inside root domain folders + `flomo/`
  - Optional `_data/signals_snapshot.json.gz` (gracefully optional)

Outputs:
  - `site/index.html`, `site/data-overview.js`, `site/data-bodies.js`, `site/manifest.json`, `site/widget-summary.json`, icons.
"""
from __future__ import annotations
import collections, datetime, gzip, hashlib, importlib, json, math, re, shutil, struct, subprocess, sys, time, zlib
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parent
OUT_DIR = ROOT / "site"

sys.path.insert(0, str(SCRIPT_DIR))
import demo_en_corpus
import kb_config
from md_engine import render_markdown


def split_fm(text: str) -> tuple[str, str]:
    if text.startswith("---\n"):
        parts = text.split("\n---\n", 1)
        if len(parts) == 2:
            return parts[0][4:], parts[1]
    return "", text


def parse_fm(fm_text: str) -> dict:
    d: dict = {}
    for line in fm_text.splitlines():
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        k, v = k.strip(), v.strip()
        if v.startswith("[") and v.endswith("]"):
            try:
                d[k] = json.loads(v)
            except ValueError:
                d[k] = []
        elif v.startswith('"') and v.endswith('"'):
            try:
                d[k] = json.loads(v)
            except ValueError:
                d[k] = v.strip('"')
        else:
            d[k] = v
    return d


def clean_excerpt(body: str, limit: int = 120) -> str:
    s = re.sub(r"```[\s\S]*?```", " ", body)
    s = re.sub(r"!\[[^\]]*\]\([^)]+\)", "", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"^\s*#+\s+[^\n]*", "", s, flags=re.M)
    s = re.sub(r"[#*`|>-]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return (s[:limit] + "…") if len(s) > limit else s


def make_doc_id(rel_posix: str) -> str:
    if rel_posix == "flomo/flomo_笔记.md":
        return "atlas-inbox-flomo"
    if rel_posix == "flomo/当前思考的问题.md":
        return "atlas-inbox-questions"
    return "kb-" + hashlib.sha1(rel_posix.encode("utf-8")).hexdigest()[:10]


def infer_note_date(explicit_date: str, file_path: Path) -> tuple[str, bool]:
    dt = (explicit_date or "").strip().strip('"')
    if re.match(r"^\d{4}-\d{2}-\d{2}", dt):
        return dt[:10], False
    if re.match(r"^\d{4}-\d{2}$", dt):
        return dt + "-15", False
    m = re.search(r"(20\d{2}-\d{2}-\d{2})", file_path.name)
    if m:
        return m.group(1), False
    return datetime.date.fromtimestamp(file_path.stat().st_mtime).strftime("%Y-%m-%d"), True


def collect_git_revisions() -> dict:
    counts: collections.Counter = collections.Counter()
    try:
        out = subprocess.check_output(
            ["git", "-c", "core.quotepath=false", "log", "--name-only", "--pretty=format:"],
            cwd=str(ROOT),
            text=True,
            stderr=subprocess.DEVNULL,
        )
        for ln in out.splitlines():
            p = ln.strip().strip('"')
            if p.endswith(".md"):
                counts[p] += 1
    except Exception:
        pass
    return counts


def render_logo_png(size: int) -> bytes:
    star_poly = [
        (17.1, 3.6), (18.05, 5.95), (20.4, 6.9), (18.05, 7.85),
        (17.1, 10.2), (16.15, 7.85), (13.8, 6.9), (16.15, 5.95),
    ]

    def in_poly(px: float, py: float) -> bool:
        inside = False
        j = len(star_poly) - 1
        for i, (xi, yi) in enumerate(star_poly):
            xj, yj = star_poly[j]
            if ((yi > py) != (yj > py)) and (px < (xj - xi) * (py - yi) / (yj - yi + 1e-12) + xi):
                inside = not inside
            j = i
        return inside

    def arc_hit(px: float, py: float, r: float, a0: float, a1: float, hw: float) -> bool:
        dx, dy = px - 12.0, py - 12.0
        ang = (math.degrees(math.atan2(dy, dx)) + 360.0) % 360.0
        if ((ang - a0) % 360.0) <= ((a1 - a0) % 360.0):
            return abs(math.hypot(dx, dy) - r) <= hw
        for ad in (a0, a1):
            rad = math.radians(ad)
            if math.hypot(px - (12.0 + r * math.cos(rad)), py - (12.0 + r * math.sin(rad))) <= hw:
                return True
        return False

    rows = bytearray()
    scale = 24.0 / size
    offsets = (-0.33, 0.0, 0.33)
    for py_i in range(size):
        rows.append(0)
        for px_i in range(size):
            r_acc = g_acc = b_acc = a_acc = 0
            for oy in offsets:
                y = (py_i + 0.5 + oy) * scale
                dy_b = max(0.0, abs(y - 12.0) - 6.5)
                for ox in offsets:
                    x = (px_i + 0.5 + ox) * scale
                    dx_b = max(0.0, abs(x - 12.0) - 6.5)
                    if dx_b * dx_b + dy_b * dy_b > 30.25:
                        continue
                    cr, cg, cb = 30, 58, 95
                    if arc_hit(x, y, 7.75, 12.0, 258.0, 0.98):
                        cr, cg, cb = 255, 255, 255
                    elif arc_hit(x, y, 4.2, 16.5, 253.5, 0.96) or in_poly(x, y):
                        cr, cg, cb = 147, 197, 253
                    r_acc += cr
                    g_acc += cg
                    b_acc += cb
                    a_acc += 255
            if a_acc == 0:
                rows.extend((0, 0, 0, 0))
            else:
                hits = a_acc // 255
                rows.extend((r_acc // hits, g_acc // hits, b_acc // hits, a_acc // 9))

    def chunk(tag: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(bytes(rows), 9)) + chunk(b"IEND", b"")


def build() -> None:
    cfg = kb_config.load_config()
    owner_name = cfg["ownerName"]
    default_locale = cfg.get("defaultLocale", "en")
    catalog = kb_config.load_catalog()
    domain_folders = kb_config.get_domain_folders(catalog)
    root_meta = {rtid: (fd, lbl) for fd, lbl, rtid in domain_folders}
    root_en_map = {t["id"]: t.get("name_en", t["name"]) for t in catalog["tags"] if t.get("depth") == 1}
    leaf_by_id = {t["id"]: t for t in catalog["tags"] if t.get("depth") == 2}
    default_root_tid = domain_folders[0][2] if domain_folders else "kb.01"

    name_to_tid: dict[str, str] = {}
    for t in catalog["tags"]:
        if t.get("depth") == 2:
            name_to_tid[t["name"]] = t["id"]
            if t.get("name_en"):
                name_to_tid[t["name_en"]] = t["id"]
    tid_to_parent = {t["id"]: t.get("parent_id") for t in catalog["tags"]}
    git_revs = collect_git_revisions()

    path_to_id: dict[str, str] = {}
    raw_files = []
    for folder, label, root_tid in domain_folders:
        fdir = ROOT / folder
        if not fdir.exists():
            continue
        for p in sorted(fdir.rglob("*.md")):
            if p.name == "_index.md":
                continue
            rel = p.relative_to(ROOT).as_posix()
            did = make_doc_id(rel)
            path_to_id[rel] = did
            raw_files.append((folder, label, root_tid, p, rel, did))

    flomo_standalone_files = []
    flomo_dir = ROOT / "flomo"
    if flomo_dir.exists():
        for fp in sorted(flomo_dir.rglob("*.md")):
            if fp.name in ("README.md", "_index.md", "flomo_笔记.md", "当前思考的问题.md"):
                continue
            frel = fp.relative_to(ROOT).as_posix()
            fdid = make_doc_id(frel)
            path_to_id[frel] = fdid
            flomo_standalone_files.append((fp, frel, fdid))

    for extra_rel in ("flomo/flomo_笔记.md", "flomo/当前思考的问题.md"):
        if (ROOT / extra_rel).exists():
            path_to_id[extra_rel] = make_doc_id(extra_rel)

    notes_overview = []
    docs_bodies = {}
    outbound_links: dict[str, set[str]] = collections.defaultdict(set)
    inbound_links: dict[str, set[str]] = collections.defaultdict(set)
    depth_counts = {"L3": 0, "L2": 0, "L1": 0, "L0": 0}
    total_chars = 0
    any_demo_notes = False

    for folder, label, root_tid, p, rel, did in raw_files:
        raw_txt = p.read_text(encoding="utf-8", errors="ignore")
        fm_raw, body = split_fm(raw_txt)
        meta = parse_fm(fm_raw)
        is_demo = str(meta.get("demo", "")).lower() == "true"
        if is_demo:
            any_demo_notes = True

        title = meta.get("title") or ""
        if not title:
            for ln in body.splitlines()[:10]:
                if ln.startswith("# "):
                    title = ln[2:].strip()
                    break
        if not title:
            title = p.stem

        body_for_render = re.sub(r"^\s*#\s+" + re.escape(title) + r"\s*\n", "", body, count=1)
        rendered_html, toc = render_markdown(body_for_render, rel, path_to_id)
        for target_id in re.findall(r'data-doc-id="([^"]+)"', rendered_html):
            if target_id != did:
                outbound_links[did].add(target_id)
                inbound_links[target_id].add(did)

        chars = len(re.sub(r"\s+", "", re.sub(r"!\[[^\]]*\]\([^)]+\)", "", body)))
        imgs = rendered_html.count("<figure")
        mermaids = rendered_html.count('class="mermaid"')

        depth = meta.get("depth", "L1")
        if depth not in depth_counts:
            depth = "L1"
        depth_counts[depth] += 1
        total_chars += chars

        rel_inside = p.relative_to(ROOT / folder)
        sub = rel_inside.parts[0] if len(rel_inside.parts) > 1 else label
        disp_date, is_est = infer_note_date(str(meta.get("date", "")), p)
        tags = meta.get("tags", []) if isinstance(meta.get("tags"), list) else []
        tag_ids = list(dict.fromkeys(name_to_tid[tg] for tg in tags if tg in name_to_tid))
        if not tag_ids:
            tag_ids = [t["id"] for t in catalog["tags"] if t.get("parent_id") == root_tid][:1]

        gh_url = kb_config.github_blob_url(cfg, rel, edit=False)
        doc_record = {
            "title": title,
            "crumb": f"{folder.replace('_', ' ')} / {sub}",
            "github_url": gh_url,
            "chars": chars,
            "toc": toc,
            "html": rendered_html,
        }
        note_record = {
            "id": did,
            "title": title,
            "folder": folder,
            "domain": label,
            "rootTid": root_tid,
            "sub": sub,
            "path": rel,
            "github_url": gh_url,
            "type": meta.get("type", "concept"),
            "depth": depth,
            "tags": [leaf_by_id[tid]["name"] for tid in tag_ids if tid in leaf_by_id],
            "tag_ids": tag_ids,
            "date": disp_date,
            "dateEst": is_est,
            "chars": chars,
            "imgs": imgs,
            "mermaids": mermaids,
            "excerpt": clean_excerpt(body, 96),
        }

        if is_demo and rel in demo_en_corpus.DEMO_NOTES_EN:
            title_en, md_en = demo_en_corpus.DEMO_NOTES_EN[rel]
            html_en, toc_en = render_markdown(md_en, rel, path_to_id)
            primary_en = leaf_by_id[tag_ids[0]].get("name_en", "") if tag_ids and tag_ids[0] in leaf_by_id else ""
            code_num = folder.split("_", 1)[0]
            crumb_en = f"{code_num} {root_en_map.get(root_tid, label)}" + (f" / {primary_en}" if primary_en else "")
            words_en = len(re.findall(r"[A-Za-z0-9_'-]+", md_en))
            doc_record["title_en"] = title_en
            doc_record["crumb_en"] = crumb_en
            doc_record["toc_en"] = toc_en
            doc_record["html_en"] = html_en
            doc_record["words_en"] = words_en
            note_record["title_en"] = title_en
            note_record["excerpt_en"] = clean_excerpt(md_en, 132)
            note_record["words_en"] = words_en

        docs_bodies[did] = doc_record
        notes_overview.append(note_record)

    for n in notes_overview:
        did = n["id"]
        revs = max(1, int(git_revs.get(n["path"], 0)) + 1)
        links = len(outbound_links[did] | inbound_links[did])
        depth_bonus = 2 if n["depth"] == "L3" else (1 if n["depth"] == "L2" else 0)
        char_bonus = min(3, n["chars"] // 2500)
        media_bonus = 1 if (n["mermaids"] > 0 or n["imgs"] > 0) else 0
        n["revs"] = revs
        n["links"] = links
        n["activity"] = revs * 2 + links * 3 + depth_bonus + char_bonus + media_bonus

    has_user_questions = False
    q_file = ROOT / "flomo/当前思考的问题.md"
    if q_file.exists():
        raw_q = q_file.read_text(encoding="utf-8", errors="ignore")
        _, qbody = split_fm(raw_q)
        qbody_clean = re.sub(r"^\s*#\s+[^\n]+\n", "", qbody, count=1)
        q_html, q_toc = render_markdown(qbody_clean, "flomo/当前思考的问题.md", path_to_id)
        q_doc = {
            "title": "当前关注",
            "crumb": f"{owner_name} / 当前关注",
            "github_url": kb_config.github_blob_url(cfg, "flomo/当前思考的问题.md", edit=False),
            "edit_url": kb_config.github_blob_url(cfg, "flomo/当前思考的问题.md", edit=True),
            "chars": len(re.sub(r"\s+", "", qbody)),
            "toc": q_toc,
            "html": q_html,
        }
        if any_demo_notes:
            q_html_en, q_toc_en = render_markdown(demo_en_corpus.DEMO_QUESTIONS_EN_MD, "flomo/当前思考的问题.md", path_to_id)
            q_doc["title_en"] = "Current Focus"
            q_doc["crumb_en"] = f"{owner_name} / Current Focus"
            q_doc["toc_en"] = q_toc_en
            q_doc["html_en"] = q_html_en
            q_doc["words_en"] = len(re.findall(r"[A-Za-z0-9_'-]+", demo_en_corpus.DEMO_QUESTIONS_EN_MD))
        docs_bodies["atlas-inbox-questions"] = q_doc
        has_user_questions = True

    flomo_notes = []
    for fp, frel, fdid in flomo_standalone_files:
        raw_txt = fp.read_text(encoding="utf-8", errors="ignore")
        fm_raw, body = split_fm(raw_txt)
        meta = parse_fm(fm_raw)
        title = meta.get("title") or fp.stem
        body_for_render = re.sub(r"^\s*#\s+" + re.escape(title) + r"\s*\n", "", body, count=1)
        rendered_html, toc = render_markdown(body_for_render, frel, path_to_id)
        chars = len(re.sub(r"\s+", "", re.sub(r"!\[[^\]]*\]\([^)]+\)", "", body)))
        disp_date, _ = infer_note_date(str(meta.get("date", "")), fp)
        tags = meta.get("tags", []) if isinstance(meta.get("tags"), list) else []
        tag_ids = list(dict.fromkeys(name_to_tid[tg] for tg in tags if tg in name_to_tid))
        depth = meta.get("depth", "L1") if meta.get("depth") in ("L0", "L1", "L2", "L3") else "L1"
        gh_url = kb_config.github_blob_url(cfg, frel, edit=False)
        docs_bodies[fdid] = {
            "title": title,
            "crumb": f"Flomo 随手记 / {fp.parent.relative_to(ROOT / 'flomo').as_posix()}".rstrip(" /."),
            "crumb_en": f"Quick Memos / {fp.parent.relative_to(ROOT / 'flomo').as_posix()}".rstrip(" /."),
            "github_url": gh_url,
            "edit_url": kb_config.github_blob_url(cfg, frel, edit=True),
            "chars": chars,
            "toc": toc,
            "html": rendered_html,
        }
        entry = {
            "id": fdid,
            "title": title,
            "path": frel,
            "github_url": gh_url,
            "type": meta.get("type", "thought"),
            "depth": depth,
            "tags": [leaf_by_id[tid]["name"] for tid in tag_ids if tid in leaf_by_id],
            "tag_ids": tag_ids,
            "date": disp_date,
            "chars": chars,
            "activity": max(2, 2 + min(3, chars // 2000)),
            "excerpt": clean_excerpt(body, 96),
            "fromFlomo": True,
        }
        flomo_notes.append(entry)
        if tag_ids:
            p_root = tid_to_parent.get(tag_ids[0]) or default_root_tid
            fd_c, fd_l = root_meta.get(p_root, domain_folders[0][:2])
            notes_overview.append({
                **entry,
                "folder": fd_c,
                "domain": fd_l,
                "rootTid": p_root,
                "sub": "Flomo 随手记",
                "dateEst": False,
                "imgs": rendered_html.count("<figure"),
                "mermaids": rendered_html.count('class="mermaid"'),
                "revs": 1,
                "links": 0,
            })
            depth_counts[depth] += 1
            total_chars += chars

    flomo_memos = []
    flomo_file = ROOT / "flomo/flomo_笔记.md"
    if flomo_file.exists():
        raw_fl = flomo_file.read_text(encoding="utf-8", errors="ignore")
        fl_fm, fbody = split_fm(raw_fl)
        fl_is_demo = "demo: true" in fl_fm.lower()
        fl_html, fl_toc = render_markdown(fbody, "flomo/flomo_笔记.md", path_to_id)
        fl_doc = {
            "title": "Flomo 挂历",
            "title_en": "Quick Memos Stream",
            "crumb": f"{owner_name} / Flomo 挂历",
            "crumb_en": f"{owner_name} / Quick Memos",
            "github_url": kb_config.github_blob_url(cfg, "flomo/flomo_笔记.md", edit=False),
            "chars": len(re.sub(r"\s+", "", fbody)),
            "toc": fl_toc[:60],
            "html": fl_html,
        }
        chunks = re.split(r"^##\s+(\d{4}-\d{2}-\d{2}[^\n]*)\n", fbody, flags=re.M)
        en_md_blocks = []
        for idx, i in enumerate(range(1, len(chunks), 2)):
            raw_hdr = chunks[i].strip()
            dt = raw_hdr[:10]
            content = chunks[i + 1].strip()
            tags = re.findall(r"#([\w\u4e00-\u9fa5/]+)", content)
            main_tag = tags[0] if tags else "闪念"
            clean_b = re.sub(r"#[\w\u4e00-\u9fa5/]+", "", content).strip()
            memo_item = {
                "id": f"flomo-{idx}",
                "date": dt,
                "tag": main_tag,
                "chars": len(re.sub(r"\s+", "", content)),
                "excerpt": clean_excerpt(clean_b or content, 100),
                "fullText": content,
            }
            if fl_is_demo and idx < len(demo_en_corpus.DEMO_FLOMO_EN):
                tag_en, txt_en = demo_en_corpus.DEMO_FLOMO_EN[idx]
                memo_item["tag_en"] = tag_en
                memo_item["excerpt_en"] = clean_excerpt(txt_en, 130)
                memo_item["fullText_en"] = f"#{tag_en} {txt_en}"
                en_md_blocks.append(f"## {raw_hdr}\n\n#{tag_en} {txt_en}")
            flomo_memos.append(memo_item)

        if fl_is_demo and en_md_blocks:
            en_fl_md = "\n\n".join(en_md_blocks)
            fl_html_en, fl_toc_en = render_markdown(en_fl_md, "flomo/flomo_笔记.md", path_to_id)
            fl_doc["html_en"] = fl_html_en
            fl_doc["toc_en"] = fl_toc_en[:60]
            fl_doc["words_en"] = len(re.findall(r"[A-Za-z0-9_'-]+", en_fl_md))
        docs_bodies["atlas-inbox-flomo"] = fl_doc

    signals_overview = []
    signals_bodies = {}
    snap_path = kb_config.find_signals_snapshot()
    if snap_path and snap_path.exists():
        sz = json.loads(gzip.decompress(snap_path.read_bytes()).decode("utf-8"))
        sig_is_demo = bool(sz.get("demo"))
        for idx, s in enumerate(sz.get("signals", [])):
            valid_tids = [tid for tid in (s.get("tag_ids") or []) if tid in tid_to_parent]
            if not valid_tids:
                continue
            sid = s["id"]
            parent_root = tid_to_parent.get(valid_tids[0]) or default_root_tid
            fd_code, fd_label = root_meta.get(parent_root, domain_folders[0][:2])
            first_ev = s["evidences"][0] if s.get("evidences") else {}
            excerpt = first_ev.get("quote") or first_ev.get("reason") or ""
            basis = s.get("basis", "description")
            sig_act = 3 if basis in ("full_text", "transcript") else (2 if basis == "partial_text" else 1)

            sig_ov = {
                "id": sid,
                "title": s["title"],
                "date": s["date"],
                "channel": s.get("channel", "采集"),
                "basis": basis,
                "activity": sig_act,
                "folder": fd_code,
                "domain": fd_label,
                "rootTid": parent_root,
                "tag_ids": valid_tids,
                "excerpt": excerpt[:110],
            }
            sig_bd = {
                "url": s.get("url", ""),
                "archive_url": s.get("archive_url", ""),
                "path": s.get("path", ""),
                "evidences": s.get("evidences", []),
            }

            if sig_is_demo:
                leaf = leaf_by_id.get(valid_tids[0], {})
                tag_en = leaf.get("name_en", "Systems")
                defn_en = leaf.get("definition_en", "Curated reference note.")
                tpl_title, tpl_reason = demo_en_corpus.SIGNAL_TEMPLATES_EN[idx % len(demo_en_corpus.SIGNAL_TEMPLATES_EN)]
                ch_en = demo_en_corpus.SIGNAL_CHANNELS_EN[idx % len(demo_en_corpus.SIGNAL_CHANNELS_EN)]
                t_en = tpl_title.format(tag=tag_en).strip()
                if t_en and t_en[0].islower():
                    t_en = t_en[0].upper() + t_en[1:]
                r_en = tpl_reason.format(tag=tag_en, defn=defn_en)
                sig_ov["title_en"] = t_en
                sig_ov["channel_en"] = ch_en
                sig_ov["excerpt_en"] = r_en[:128]
                sig_bd["evidences_en"] = [
                    {
                        "tag_id": valid_tids[0],
                        "quote": f"Simulated external reading signal (#demo) under '{tag_en}' — {defn_en}",
                        "reason": r_en,
                    }
                ]

            signals_overview.append(sig_ov)
            signals_bodies[sid] = sig_bd

    import clean_ui_template
    importlib.reload(clean_ui_template)
    CLEAN_HTML_SHELL = clean_ui_template.CLEAN_HTML_SHELL

    overview_payload = {
        "generatedAt": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
        "config": {
            "ownerName": owner_name,
            "defaultLocale": default_locale,
            "subtitle": cfg.get("subtitle", ""),
            "subtitleEn": cfg.get("subtitleEn", ""),
            "githubRepo": cfg.get("githubRepo", ""),
        },
        "totalNotes": len(notes_overview),
        "totalChars": total_chars,
        "depthCounts": depth_counts,
        "hasUserQuestions": has_user_questions,
        "catalog": catalog,
        "notes": notes_overview,
        "flomo": flomo_memos,
        "flomoNotes": flomo_notes,
        "signals": signals_overview,
    }
    bodies_payload = {
        "docs": docs_bodies,
        "signals": signals_bodies,
    }

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for v_name in ("d3.v7.min.js", "gsap.min.js"):
        vp = SCRIPT_DIR / "vendor" / v_name
        if vp.exists():
            shutil.copyfile(vp, OUT_DIR / v_name)

    ov_js = "window.ATLAS_OVERVIEW=" + json.dumps(overview_payload, ensure_ascii=False, separators=(",", ":")) + ";"
    bd_js = "window.ATLAS_BODIES=" + json.dumps(bodies_payload, ensure_ascii=False, separators=(",", ":")) + ";"

    ver = str(int(time.time()))
    safe_owner_html = (
        owner_name.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")
    )
    html_out = (
        CLEAN_HTML_SHELL
        .replace("__OWNER_NAME__", safe_owner_html)
        .replace('href="manifest.json"', f'href="manifest.json?v={ver}"')
        .replace('href="icon.svg"', f'href="icon.svg?v={ver}"')
        .replace('href="favicon.png"', f'href="favicon.png?v={ver}"')
        .replace('href="favicon.ico"', f'href="favicon.ico?v={ver}"')
        .replace('href="apple-touch-icon.png"', f'href="apple-touch-icon.png?v={ver}"')
        .replace('src="d3.v7.min.js"', f'src="d3.v7.min.js?v={ver}"')
        .replace('src="gsap.min.js"', f'src="gsap.min.js?v={ver}"')
        .replace('src="data-overview.js"', f'src="data-overview.js?v={ver}"')
        .replace('src="data-bodies.js"', f'src="data-bodies.js?v={ver}"')
    )
    (OUT_DIR / "index.html").write_text(html_out, encoding="utf-8")
    (OUT_DIR / "data-overview.js").write_text(ov_js, encoding="utf-8")
    (OUT_DIR / "data-bodies.js").write_text(bd_js, encoding="utf-8")

    icon_svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 24 24" fill="none">'
        '<rect width="24" height="24" rx="5.5" fill="#1e3a5f"/>'
        '<path d="M19.5 13.6 A7.8 7.8 0 1 1 10.4 4.3" stroke="#ffffff" stroke-width="1.95" stroke-linecap="round"/>'
        '<path d="M15.6 13.2 A4.2 4.2 0 1 1 10.8 8.0" stroke="#93c5fd" stroke-width="1.95" stroke-linecap="round"/>'
        '<path d="M17.1 3.6 L18.05 5.95 L20.4 6.9 L18.05 7.85 L17.1 10.2 L16.15 7.85 L13.8 6.9 L16.15 5.95 Z" fill="#93c5fd"/></svg>'
    )
    (OUT_DIR / "icon.svg").write_text(icon_svg, encoding="utf-8")
    png64 = render_logo_png(64)
    png180 = render_logo_png(180)
    (OUT_DIR / "favicon.png").write_bytes(png64)
    (OUT_DIR / "apple-touch-icon.png").write_bytes(png180)
    ico_hdr = struct.pack("<HHH", 0, 1, 1) + struct.pack("<BBBBHHII", 64, 64, 0, 0, 1, 32, len(png64), 22)
    (OUT_DIR / "favicon.ico").write_bytes(ico_hdr + png64)

    manifest = {
        "name": owner_name,
        "short_name": owner_name,
        "start_url": "./index.html",
        "display": "standalone",
        "background_color": "#ffffff",
        "theme_color": "#1e3a5f",
        "icons": [
            {"src": f"favicon.png?v={ver}", "sizes": "64x64", "type": "image/png", "purpose": "any"},
            {"src": f"apple-touch-icon.png?v={ver}", "sizes": "180x180", "type": "image/png", "purpose": "any"},
            {"src": f"icon.svg?v={ver}", "sizes": "any", "type": "image/svg+xml", "purpose": "any"},
        ],
    }
    (OUT_DIR / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    dom_summary = []
    for fd_code, fd_label, rtid in domain_folders:
        p_list = [n for n in notes_overview if n["rootTid"] == rtid]
        s_cnt = sum(1 for s in signals_overview if s["rootTid"] == rtid)
        dom_summary.append({
            "id": rtid,
            "name": fd_label,
            "name_en": root_en_map.get(rtid, fd_label),
            "personal": len(p_list),
            "l2_l3": sum(1 for n in p_list if n["depth"] in ("L2", "L3")),
            "signals": s_cnt,
        })
    recent_notes = sorted(notes_overview, key=lambda x: x.get("date", ""), reverse=True)[:5]
    widget_payload = {
        "ownerName": owner_name,
        "defaultLocale": default_locale,
        "updatedAt": overview_payload["generatedAt"],
        "totals": {"personal": len(notes_overview), "signals": len(signals_overview), "flomo": len(flomo_memos)},
        "depthCounts": depth_counts,
        "domains": dom_summary,
        "recentNotes": [
            {
                "title": n["title"],
                "title_en": n.get("title_en", n["title"]),
                "depth": n["depth"],
                "domain": n["domain"],
                "date": n["date"],
            }
            for n in recent_notes
        ],
    }
    (OUT_DIR / "widget-summary.json").write_text(json.dumps(widget_payload, ensure_ascii=False, indent=2), encoding="utf-8")

    print(
        f"Built '{owner_name}' bilingual site/ (defaultLocale={default_locale}):\n"
        f"  - index.html       : {len(html_out.encode('utf-8'))//1024} KB\n"
        f"  - data-overview.js : {len(ov_js.encode('utf-8'))//1024} KB ({len(notes_overview)} notes, {len(flomo_memos)} memos, {len(signals_overview)} signals)\n"
        f"  - data-bodies.js   : {len(bd_js.encode('utf-8'))//1024} KB"
    )


if __name__ == "__main__":
    build()
