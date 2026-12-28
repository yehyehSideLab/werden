#!/usr/bin/env python3
"""Zero-Manual-Tagging Note Archiver & Flomo Memo Writer (CLI & Local Desktop Backend)."""
from __future__ import annotations
import argparse, base64, datetime, re, sys, tempfile, urllib.parse
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parent
FLOMO_MD_PATH = ROOT / "flomo/flomo_笔记.md"

sys.path.insert(0, str(SCRIPT_DIR))
import auto_classify
import upload_assets


def sanitize_filename(name: str) -> str:
    stem = Path(name).stem.strip()
    s = re.sub(r'[\\/:*?"<>|]+', "_", stem)
    s = re.sub(r"[\s\-]+", "_", s).strip("_") or "note"
    return s + ".md"


def unique_dest_path(dest_dir: Path, filename: str, overwrite: bool = False) -> Path:
    dest_dir.mkdir(parents=True, exist_ok=True)
    cand = dest_dir / sanitize_filename(filename)
    if overwrite or not cand.exists():
        return cand
    stem = cand.stem
    i = 2
    while (dest_dir / f"{stem}_{i}.md").exists():
        i += 1
    return dest_dir / f"{stem}_{i}.md"


def rewrite_external_images(raw_md: str, source_base_dir: Path, store_assets: bool = True) -> tuple[str, int]:
    fences: list[str] = []

    def stash_fence(m):
        fences.append(m.group(0))
        return f"\x00FENCE_{len(fences)-1}\x00"

    masked = re.sub(r"```[\s\S]*?```", stash_fence, raw_md)
    count = 0
    cache: dict[Path, str] = {}

    def handle_url(raw_url: str) -> str:
        nonlocal count
        if upload_assets.is_remote(raw_url):
            return raw_url
        clean = urllib.parse.unquote(raw_url.strip().split("#")[0].split("?")[0])
        if not clean:
            return raw_url
        cand = (source_base_dir / clean).resolve()
        if not cand.is_file():
            return raw_url
        if cand not in cache:
            data, out_ext = upload_assets.to_webp_bytes(cand)
            cache[cand] = upload_assets.store_blob(data, out_ext, dry_run=not store_assets)
            count += 1
        return cache[cand]

    masked = upload_assets.MD_IMG_RE.sub(lambda m: f"{m.group(1)}{handle_url(m.group(2))}{m.group(3) or ''}{m.group(4)}", masked)
    masked = upload_assets.HTML_IMG_RE.sub(lambda m: f"{m.group(1)}{handle_url(m.group(2))}{m.group(3)}", masked)
    restored = re.sub(r"\x00FENCE_(\d+)\x00", lambda m: fences[int(m.group(1))], masked)
    return restored, count


def infer_flomo_hashtag(text: str) -> str:
    explicit = re.findall(r"#([\w\u4e00-\u9fa5/]+)", text)
    if explicit:
        return explicit[0]
    low = text.lower()
    if any(k in low for k in ("复盘", "项目", "代码", "产品", "判断", "策略", "阅读")):
        return "思考复盘"
    if any(k in low for k in ("感谢", "庆幸", "生活", "日常")):
        return "日常记录"
    return "闪念"


def append_flomo_memo(content: str, tag: str = "auto") -> dict:
    body = (content or "").strip()
    if not body:
        raise ValueError("Flomo 内容为空")
    chosen_tag = infer_flomo_hashtag(body) if (not tag or tag == "auto") else tag.lstrip("#")
    if f"#{chosen_tag}" not in body and not re.search(r"#[\w\u4e00-\u9fa5/]+", body):
        body = f"#{chosen_tag} {body}"

    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    FLOMO_MD_PATH.parent.mkdir(parents=True, exist_ok=True)
    existing = FLOMO_MD_PATH.read_text(encoding="utf-8") if FLOMO_MD_PATH.exists() else "# Flomo 随手记\n\n"
    fm_prefix = ""
    rest = existing
    if existing.startswith("---\n"):
        parts = existing.split("\n---\n", 1)
        if len(parts) == 2:
            fm_prefix = parts[0] + "\n---\n\n"
            rest = parts[1]

    m_h1 = re.match(r"^(\s*#\s+[^\n]+\n+)", rest)
    if m_h1:
        header = fm_prefix + m_h1.group(1)
        tail = rest[m_h1.end() :]
    else:
        header = fm_prefix + "# Flomo 随手记\n\n"
        tail = rest.lstrip()

    entry_block = f"## {ts}\n\n{body}\n\n"
    FLOMO_MD_PATH.write_text(header + entry_block + tail, encoding="utf-8")
    return {"timestamp": ts, "tag": chosen_tag, "path": "flomo/flomo_笔记.md"}


def archive_single_file(md_path: Path, force_flomo: bool = False, delete_source: bool = False) -> dict:
    raw = md_path.read_text(encoding="utf-8", errors="ignore")
    rewritten, img_cnt = rewrite_external_images(raw, md_path.parent, store_assets=True)
    info = auto_classify.classify_markdown(rewritten, filename_hint=md_path.name, refresh=True)
    final_md = auto_classify.inject_frontmatter(rewritten, info)

    if force_flomo:
        dest_dir = ROOT / "flomo/notes"
    else:
        dest_dir = ROOT / info["folder"] / info["subfolder"]

    out_path = unique_dest_path(dest_dir, md_path.name)
    out_path.write_text(final_md, encoding="utf-8")
    if delete_source and md_path.resolve() != out_path.resolve():
        md_path.unlink(missing_ok=True)

    return {
        "title": info["title"],
        "relPath": out_path.relative_to(ROOT).as_posix(),
        "domain": "Flomo 随手记" if force_flomo else info["topic"],
        "type": info["type"],
        "depth": info["depth"],
        "tags": info["tags"],
        "images": img_cnt,
    }


def archive_local_target(target_str: str, force_flomo: bool = False, delete_source: bool = False) -> list[dict]:
    p = Path(target_str).expanduser().resolve()
    if not p.exists():
        raise FileNotFoundError(f"未找到路径: {target_str}")
    md_files = [p] if p.is_file() else sorted(x for x in p.rglob("*.md") if x.name != "_index.md")
    if not md_files:
        raise ValueError("目标路径下未找到 .md 文件")
    return [archive_single_file(m, force_flomo=force_flomo, delete_source=delete_source) for m in md_files]


def archive_uploaded_bundle(files_payload: list[dict], force_flomo: bool = False) -> list[dict]:
    with tempfile.TemporaryDirectory() as td:
        tdir = Path(td)
        md_paths: list[Path] = []
        for f in files_payload:
            rel_name = Path(f.get("name") or "note.md").name
            dst = tdir / rel_name
            dst.write_bytes(base64.b64decode(f["dataBase64"]))
            if dst.suffix.lower() in (".md", ".markdown"):
                md_paths.append(dst)
        if not md_paths:
            raise ValueError("上传文件中未包含 .md 文档")
        return [archive_single_file(m, force_flomo=force_flomo, delete_source=False) for m in md_paths]


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Auto-classify & archive Markdown notes or write Flomo memos.")
    ap.add_argument("path", nargs="?", help="Local .md file or directory to archive")
    ap.add_argument("--memo", help="Write a short Flomo memo directly")
    ap.add_argument("--tag", default="auto", help="Optional hashtag for --memo")
    ap.add_argument("--flomo", action="store_true", help="Store .md into flomo/notes/ instead of root domains")
    ap.add_argument("--move", action="store_true", help="Delete source .md after archiving")
    args = ap.parse_args()

    import build_site, refresh_indexes
    if args.memo:
        res = append_flomo_memo(args.memo, tag=args.tag)
        build_site.build()
        refresh_indexes.refresh()
        print(f"[FLOMO OK] {res['timestamp']} #{res['tag']} -> {res['path']}")
    elif args.path:
        items = archive_local_target(args.path, force_flomo=args.flomo, delete_source=args.move)
        build_site.build()
        refresh_indexes.refresh()
        for it in items:
            print(f"[ARCHIVED] {it['title']} -> {it['relPath']} ({it['depth']} · {', '.join(it['tags'])})")
    else:
        ap.print_help()
