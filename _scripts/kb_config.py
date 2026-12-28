#!/usr/bin/env python3
"""Central Configuration & Dynamic Taxonomy Loader for Personal Knowledge Base."""
from __future__ import annotations
import json
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parent
CONFIG_PATH = ROOT / "kb.config.json"
CATALOG_PATH = ROOT / "_data/catalog.json"
SIGNALS_SNAPSHOT_PATH = ROOT / "_data/signals_snapshot.json.gz"
LEGACY_SNAPSHOT_PATH = ROOT / "_data/spielzeit_snapshot.json.gz"

DEFAULT_CONFIG = {
    "ownerName": "MyKB",
    "subtitle": "个人认知与判断力生长仓库",
    "githubRepo": "",
    "githubBranch": "main",
    "assets": {
        "mode": "local",
        "localSubdir": "assets",
        "gcsBucket": "",
        "gcsProject": "",
        "gcsPrefix": "notes",
    },
    "features": {
        "flomo": True,
        "signals": True,
    },
}


def load_config() -> dict:
    cfg = json.loads(json.dumps(DEFAULT_CONFIG))
    if CONFIG_PATH.exists():
        user_cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
        for k, v in user_cfg.items():
            if isinstance(v, dict) and isinstance(cfg.get(k), dict):
                cfg[k].update(v)
            else:
                cfg[k] = v
    cfg["ownerName"] = (str(cfg.get("ownerName") or "").strip() or "MyKB")
    return cfg


def load_catalog() -> dict:
    return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))


def get_domain_folders(catalog: dict | None = None) -> list[tuple[str, str, str]]:
    """Returns [(folder_name, display_name, root_tag_id), ...] dynamically from catalog.json."""
    cat = catalog or load_catalog()
    roots = [t for t in cat.get("tags", []) if t.get("depth") == 1]
    out = []
    for idx, r in enumerate(roots, start=1):
        code = r.get("code") or f"{idx:02d}"
        folder = r.get("folder") or f"{code}_{r['name']}"
        out.append((folder, r["name"], r["id"]))
    return out


def github_blob_url(cfg: dict, rel_posix: str, edit: bool = False) -> str:
    repo = (cfg.get("githubRepo") or "").strip().strip("/")
    if not repo:
        return ""
    branch = (cfg.get("githubBranch") or "main").strip()
    mode = "edit" if edit else "blob"
    return f"https://github.com/{repo}/{mode}/{branch}/{rel_posix}"


def find_signals_snapshot() -> Path | None:
    if SIGNALS_SNAPSHOT_PATH.exists():
        return SIGNALS_SNAPSHOT_PATH
    if LEGACY_SNAPSHOT_PATH.exists():
        return LEGACY_SNAPSHOT_PATH
    return None
