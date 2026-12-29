#!/usr/bin/env python3
"""Generalized Bilingual Schema & Build Integrity Verifier (Deterministic Guardrail for Human & AI Agent Migrations)."""
from __future__ import annotations
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"


def fail(msg: str) -> None:
    print(f"[VERIFY FAIL] {msg}", file=sys.stderr)
    raise SystemExit(1)


def valid_tag_label(label: str) -> bool:
    s = (label or "").strip()
    if not s:
        return False
    # ASCII / English tags: 2..22 chars; CJK / mixed tags: 2..8 chars (keeps D3 subtrack column crisp)
    if all(ord(c) < 128 for c in s):
        return 2 <= len(s) <= 22
    return 2 <= len(s) <= 8


def main() -> None:
    if not (SITE / "data-overview.js").exists() or not (SITE / "index.html").exists():
        fail("Compiled site/ artifacts missing; run `python3 _scripts/build_site.py` first.")

    ov_raw = (SITE / "data-overview.js").read_text(encoding="utf-8")
    bd_raw = (SITE / "data-bodies.js").read_text(encoding="utf-8")
    html = (SITE / "index.html").read_text(encoding="utf-8")
    ui_tpl = (ROOT / "_scripts/clean_ui_template.py").read_text(encoding="utf-8")

    ov = json.loads(ov_raw[len("window.ATLAS_OVERVIEW=") : -1])
    bd = json.loads(bd_raw[len("window.ATLAS_BODIES=") : -1])

    # 1. Dynamic Taxonomy schema check (supports 1..10 roots, English or Chinese leaf tags)
    tags = ov["catalog"]["tags"]
    roots = [t for t in tags if t.get("depth") == 1]
    leaves = [t for t in tags if t.get("depth") == 2]
    if not (1 <= len(roots) <= 10) or len(leaves) < len(roots):
        fail(f"Invalid catalog structure: {len(roots)} roots and {len(leaves)} leaf tags")
    root_ids = {r["id"] for r in roots}
    leaf_ids = {t["id"] for t in leaves}
    for t in leaves:
        if t.get("parent_id") not in root_ids:
            fail(f"Leaf tag '{t['name']}' references unknown parent_id '{t.get('parent_id')}'")
        if not valid_tag_label(t["name"]):
            fail(f"Leaf tag length out of bounds (2..8 CJK or 2..22 ASCII): {t['name']}")
        if t.get("name_en") and not valid_tag_label(t["name_en"]):
            fail(f"Leaf tag name_en length out of bounds (2..22 ASCII): {t['name_en']}")

    # 2. Note metadata & date anti-corruption check
    date_re = re.compile(r"^\d{4}-\d{2}-\d{2}$")
    for n in ov["notes"]:
        if n["depth"] not in ("L0", "L1", "L2", "L3"):
            fail(f"Invalid depth on {n['path']}: {n['depth']}")
        if n.get("type") not in ("reading", "practice", "concept", "thought", "reference"):
            fail(f"Invalid type on {n['path']}: {n.get('type')}")
        if not date_re.match(str(n.get("date", ""))):
            fail(f"Invalid YYYY-MM-DD date on {n['path']}: {n.get('date')}")
        if not isinstance(n.get("activity"), int) or n["activity"] < 1:
            fail(f"Invalid activity score on {n['path']}")
        if not n.get("tag_ids") or any(tid not in leaf_ids for tid in n["tag_ids"]):
            fail(f"Invalid or missing tag_ids on {n['path']}: {n.get('tag_ids')}")
        if n["id"] not in bd["docs"]:
            fail(f"Missing compiled body for {n['path']}")

    # 3. Optional external signals schema check
    for s in ov.get("signals", []):
        sid = s.get("id", "<missing-id>")
        if not date_re.match(str(s.get("date", ""))):
            fail(f"Signal '{sid}' has invalid YYYY-MM-DD date: {s.get('date')}")
        if not s.get("tag_ids") or any(tid not in leaf_ids for tid in s["tag_ids"]):
            fail(f"Signal '{sid}' references unknown leaf tag_ids: {s.get('tag_ids')}")
        if sid not in bd.get("signals", {}):
            fail(f"Signal '{sid}' missing from data-bodies.js")

    # 4. Personalization & bilingual UI hygiene check
    owner = (ov.get("config") or {}).get("ownerName") or ""
    if not owner:
        fail("Missing config.ownerName in data-overview.js")

    for bad in ("可能", "大概", "或许", "敬请期待", "赋能", "重塑", "开启全新"):
        if bad in ui_tpl:
            fail(f"Forbidden filler copy '{bad}' found in clean_ui_template.py")
    for req_label in ("Timeline", "Library", "L2+L3", "toggleLang()"):
        if req_label not in html:
            fail(f"Required bilingual UI control '{req_label}' missing from compiled index.html")
    if "n.kind = 'personal';" not in html:
        fail("OV.notes items must carry kind='personal'")

    print(
        f"[VERIFY PASS] owner='{owner}' | locale='{(ov.get('config') or {}).get('defaultLocale', 'en')}' | "
        f"{len(roots)} roots × {len(leaves)} tags | {len(ov['notes'])} notes | "
        f"{len(ov['flomo'])} memos | {len(ov['signals'])} signals."
    )


if __name__ == "__main__":
    main()
