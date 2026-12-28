#!/usr/bin/env python3
"""Generalized Schema & Build Integrity Verifier (Deterministic Guardrail for Human & AI Agent Migrations)."""
from __future__ import annotations
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"


def fail(msg: str) -> None:
    print(f"[VERIFY FAIL] {msg}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    if not (SITE / "data-overview.js").exists() or not (SITE / "index.html").exists():
        fail("Compiled site/ artifacts missing; run `python3 _scripts/build_site.py` first.")

    ov_raw = (SITE / "data-overview.js").read_text(encoding="utf-8")
    bd_raw = (SITE / "data-bodies.js").read_text(encoding="utf-8")
    html = (SITE / "index.html").read_text(encoding="utf-8")
    ui_tpl = (ROOT / "_scripts/clean_ui_template.py").read_text(encoding="utf-8")

    ov = json.loads(ov_raw[len("window.ATLAS_OVERVIEW=") : -1])
    bd = json.loads(bd_raw[len("window.ATLAS_BODIES=") : -1])

    # 1. Dynamic Taxonomy schema check (supports 1..10 roots, 2..8 char leaf tags)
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
        if not (2 <= len(t["name"]) <= 8):
            fail(f"Leaf tag length out of 2..8 char bounds: {t['name']}")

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

    # 3. Optional external signals schema check (guards Agent-generated _data/signals_snapshot.json.gz)
    for s in ov.get("signals", []):
        sid = s.get("id", "<missing-id>")
        if not date_re.match(str(s.get("date", ""))):
            fail(f"Signal '{sid}' has invalid YYYY-MM-DD date: {s.get('date')}")
        if not s.get("tag_ids") or any(tid not in leaf_ids for tid in s["tag_ids"]):
            fail(f"Signal '{sid}' references unknown leaf tag_ids: {s.get('tag_ids')}")
        if sid not in bd.get("signals", {}):
            fail(f"Signal '{sid}' missing from data-bodies.js")

    # 4. Brand personalization & UI hygiene check
    owner = (ov.get("config") or {}).get("ownerName") or ""
    if not owner:
        fail("Missing config.ownerName in data-overview.js")

    for bad in ("可能", "大概", "或许", "敬请期待", "赋能", "重塑", "开启全新"):
        if bad in ui_tpl:
            fail(f"Forbidden filler copy '{bad}' found in clean_ui_template.py")
    for req_label in ("时间总览", "全知识库", "近 1 年", "L2+L3", "时间 ↓", "内化度", "活跃度"):
        if req_label not in html:
            fail(f"Required UI control label '{req_label}' missing from compiled index.html")
    if "n.kind = 'personal';" not in html:
        fail("OV.notes items must carry kind='personal'")

    print(
        f"[VERIFY PASS] owner='{owner}' | {len(roots)} roots × {len(leaves)} tags | "
        f"{len(ov['notes'])} notes | {len(ov['flomo'])} Flomo | {len(ov['signals'])} signals."
    )


if __name__ == "__main__":
    main()
