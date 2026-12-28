#!/usr/bin/env python3
"""Regenerate domain `_index.md` files and root `README.md` dynamically from `kb.config.json` & `site/data-overview.js`."""
from __future__ import annotations
import json, sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parent

sys.path.insert(0, str(SCRIPT_DIR))
import kb_config

DEPTH_TITLES = {
    "L3": "L3 · 实践验证（原创产出 / 实测复盘 / 方法论沉淀）",
    "L2": "L2 · 个人洞察与连接（含个人判断、追问或跨领域印证）",
    "L1": "L1 · 结构化拆解（已梳理框架，待补个人判断边界）",
    "L0": "L0 · 原始收集与索引",
}
TYPE_LABELS = {
    "practice": "实战产出",
    "thought": "个人思考",
    "reading": "读书/精读",
    "concept": "概念/方法",
    "reference": "资料索引",
}


def md_link(label: str, rel_url: str) -> str:
    return f"[{label}](<{rel_url}>)" if (" " in rel_url or "(" in rel_url or ")" in rel_url) else f"[{label}]({rel_url})"


def refresh(update_root_readme: bool = False) -> dict:
    cfg = kb_config.load_config()
    cat = kb_config.load_catalog()
    ov_raw = (ROOT / "site/data-overview.js").read_text(encoding="utf-8")
    ov = json.loads(ov_raw[len("window.ATLAS_OVERVIEW=") : -1])
    notes = ov["notes"]

    roots = [t for t in cat["tags"] if t.get("depth") == 1]
    domain_folders = kb_config.get_domain_folders(cat)
    root_defs = {r["id"]: r.get("definition", "") for r in roots}

    for folder, label, rtid in domain_folders:
        f_notes = [n for n in notes if n["folder"] == folder]
        desc = root_defs.get(rtid, label)
        lines = [
            f"# {folder}（主题看板）",
            "",
            f"> {desc}",
            "> 按 **内化度（`L3 → L0`）** 分层；附 **时间锚点**、**标准标签** 与 **活跃度**。",
            "",
        ]
        for d in ("L3", "L2", "L1", "L0"):
            bucket = sorted([n for n in f_notes if n["depth"] == d], key=lambda x: (x["date"], x["chars"]), reverse=True)
            if not bucket:
                continue
            lines.append(f"## {DEPTH_TITLES[d]}（{len(bucket)} 篇）")
            lines.append("")
            for n in bucket:
                rel_in_folder = n["path"][len(folder) + 1 :]
                tlabel = TYPE_LABELS.get(n["type"], n["type"])
                media = f"/{n['imgs']}图" if n.get("imgs") else ""
                tags_str = " ".join(f"`#{t}`" for t in n.get("tags", []))
                lines.append(f"- **{md_link(n['title'], rel_in_folder)}** — `{tlabel}` · {n['date'][:7]} · {n['chars']}字{media}  {tags_str}".rstrip())
            lines.append("")
        (ROOT / folder).mkdir(parents=True, exist_ok=True)
        (ROOT / folder / "_index.md").write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")

    print(f"Refreshed {len(domain_folders)} domain _index.md files ({len(notes)} notes) for '{cfg['ownerName']}'.")
    return {"notes": len(notes)}


if __name__ == "__main__":
    refresh()
