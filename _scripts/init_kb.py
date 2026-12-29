#!/usr/bin/env python3
"""One-Command Personal Knowledge Base Initializer (Bilingual EN / ZH).

Usage:
  python3 _scripts/init_kb.py --name Alex --clean-demo
  python3 _scripts/init_kb.py --name yehyeh --lang zh --repo username/notes --clean-demo
"""
from __future__ import annotations
import argparse, json, subprocess, sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parent

sys.path.insert(0, str(SCRIPT_DIR))
import kb_config


def is_demo_markdown(md_path: Path) -> bool:
    txt = md_path.read_text(encoding="utf-8", errors="ignore")
    if not txt.startswith("---\n"):
        return False
    head = txt.split("\n---\n", 1)[0]
    return any(ln.strip().lower() in ("demo: true", 'demo: "true"') for ln in head.splitlines())


def main() -> None:
    ap = argparse.ArgumentParser(description="Initialize your personal knowledge base signature, locale, folders, and site build.")
    ap.add_argument("--name", help="Your personal signature displayed in the top-left slot")
    ap.add_argument("--lang", choices=("en", "zh"), help="Default UI locale ('en' or 'zh')")
    ap.add_argument("--subtitle", help="Optional subtitle in kb.config.json")
    ap.add_argument("--repo", help="Optional GitHub repo slug (e.g. username/my-kb) for 'Source ↗' links")
    ap.add_argument("--clean-demo", action="store_true", help="Remove starter demo notes (`demo: true`) and reset sample quick memos")
    args = ap.parse_args()

    cfg = kb_config.load_config()
    if args.name:
        cfg["ownerName"] = args.name.strip()
    elif sys.stdin.isatty() and cfg.get("ownerName") in ("MyKB", ""):
        entered = input("Enter your personal signature for the top-left header: ").strip()
        if entered:
            cfg["ownerName"] = entered

    if args.lang:
        cfg["defaultLocale"] = args.lang
    locale = cfg.get("defaultLocale", "en")

    if args.subtitle:
        if locale == "en":
            cfg["subtitleEn"] = args.subtitle.strip()
        else:
            cfg["subtitle"] = args.subtitle.strip()

    if args.repo is not None:
        cfg["githubRepo"] = args.repo.strip()
    elif cfg.get("githubRepo") == "yehyehSideLab/werden":
        detected_repo = ""
        try:
            rem = subprocess.check_output(["git", "remote", "get-url", "origin"], cwd=str(ROOT), text=True, stderr=subprocess.DEVNULL).strip()
            if "github.com" in rem and "yehyehSideLab/werden" not in rem:
                slug = rem.split("github.com")[-1].lstrip(":/").removesuffix(".git").strip("/")
                if "/" in slug:
                    detected_repo = slug
        except Exception:
            pass
        cfg["githubRepo"] = detected_repo

    kb_config.CONFIG_PATH.write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    cat = kb_config.load_catalog()
    removed_demos = 0
    if args.clean_demo:
        for p in sorted(ROOT.glob("[0-9][0-9]_*")):
            if not p.is_dir():
                continue
            for md in list(p.rglob("*.md")):
                if md.name == "_index.md" or is_demo_markdown(md):
                    if md.name != "_index.md":
                        removed_demos += 1
                    md.unlink()
            for sub in sorted(p.rglob("*"), reverse=True):
                if sub.is_dir() and not any(sub.iterdir()):
                    sub.rmdir()
            if not any(p.iterdir()):
                p.rmdir()
        snap = kb_config.SIGNALS_SNAPSHOT_PATH
        if snap.exists():
            try:
                import gzip
                sz = json.loads(gzip.decompress(snap.read_bytes()).decode("utf-8"))
                if sz.get("demo") is True:
                    snap.unlink()
            except Exception:
                pass

    for folder, _, _ in kb_config.get_domain_folders(cat):
        fdir = ROOT / folder
        fdir.mkdir(parents=True, exist_ok=True)

    flomo_dir = ROOT / "flomo/notes"
    flomo_dir.mkdir(parents=True, exist_ok=True)
    flomo_md = ROOT / "flomo/flomo_笔记.md"
    q_md = ROOT / "flomo/当前思考的问题.md"

    empty_flomo = "# Quick Memos\n\n" if locale == "en" else "# Flomo 随手记\n\n"
    empty_questions = (
        "# Current Focus\n\n- Record the core research questions you are actively tracking.\n"
        if locale == "en"
        else "# 当前思考的问题\n\n- 在此记录你近期持续追踪的核心问题。\n"
    )

    if args.clean_demo and flomo_md.exists() and is_demo_markdown(flomo_md):
        flomo_md.write_text(empty_flomo, encoding="utf-8")
    elif not flomo_md.exists():
        flomo_md.write_text(empty_flomo, encoding="utf-8")

    if args.clean_demo or not q_md.exists():
        q_md.write_text(empty_questions, encoding="utf-8")

    subprocess.run([sys.executable, str(SCRIPT_DIR / "build_site.py")], cwd=str(ROOT), check=True)
    subprocess.run([sys.executable, str(SCRIPT_DIR / "refresh_indexes.py")], cwd=str(ROOT), check=True)
    subprocess.run([sys.executable, str(SCRIPT_DIR / "verify_release.py")], cwd=str(ROOT), check=True)

    msg = f"Initialized knowledge base for '{cfg['ownerName']}' (locale={locale})"
    if removed_demos:
        msg += f", cleaned {removed_demos} starter demo notes"
    print(f"[OK] {msg} -> open site/index.html or run `python3 _scripts/desktop_server.py`")


if __name__ == "__main__":
    main()
