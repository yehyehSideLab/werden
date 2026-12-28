#!/usr/bin/env python3
"""Pluggable Local-First WebP & Optional GCS Asset Pipeline.

Modes (configured in `kb.config.json` -> `assets.mode`):
  - `"local"` (default, zero cloud setup): compresses raster images to WebP under `site/assets/<sha16>.webp`
    and rewrites Markdown links to `assets/<sha16>.webp`.
  - `"gcs"` (optional cloud bucket): uploads WebP to `gs://<gcsBucket>/<gcsPrefix>/<sha16>.webp`.
"""
from __future__ import annotations
import hashlib, io, os, re, shutil, subprocess, sys, tempfile, urllib.parse
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parent

sys.path.insert(0, str(SCRIPT_DIR))
import kb_config

RASTER_EXTS = {".png", ".jpg", ".jpeg", ".bmp", ".tiff", ".tif", ".webp"}
PASSTHROUGH_EXTS = {".svg", ".pdf", ".gif", ".m4a", ".mp3", ".mp4"}

MD_IMG_RE = re.compile(r'(!\[[^\]]*\]\()([^)\s]+)(\s+"[^"]*")?(\))')
HTML_IMG_RE = re.compile(r'(<img\b[^>]*?\bsrc=["\'])([^"\']+)(["\'])', re.I)


def is_remote(url: str) -> bool:
    u = url.strip().lower()
    return u.startswith(("http://", "https://", "data:", "#", "mailto:", "assets/"))


def to_webp_bytes(src: Path) -> tuple[bytes, str]:
    ext = src.suffix.lower()
    if ext == ".webp":
        return src.read_bytes(), ".webp"
    if ext in PASSTHROUGH_EXTS:
        return src.read_bytes(), ext
    if ext in RASTER_EXTS:
        cwebp_bin = shutil.which("cwebp") or ("/opt/homebrew/bin/cwebp" if Path("/opt/homebrew/bin/cwebp").exists() else None)
        if cwebp_bin:
            with tempfile.TemporaryDirectory() as td:
                work_in = Path(td) / f"in{ext}"
                shutil.copy2(src, work_in)
                sips_bin = shutil.which("sips")
                if sips_bin:
                    subprocess.run([sips_bin, "-Z", "2400", str(work_in)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                work_out = Path(td) / "out.webp"
                subprocess.run([cwebp_bin, "-quiet", "-q", "84", str(work_in), "-o", str(work_out)], check=True)
                return work_out.read_bytes(), ".webp"
        try:
            from PIL import Image
            with Image.open(src) as im:
                if im.mode not in ("RGB", "RGBA"):
                    im = im.convert("RGBA" if "A" in im.getbands() else "RGB")
                if max(im.size) > 2400:
                    im.thumbnail((2400, 2400))
                buf = io.BytesIO()
                im.save(buf, format="WEBP", quality=84)
                return buf.getvalue(), ".webp"
        except ImportError:
            return src.read_bytes(), ext
    return src.read_bytes(), ext or ".bin"


def store_blob(data: bytes, ext: str, dry_run: bool = False) -> str:
    cfg = kb_config.load_config()
    assets_cfg = cfg.get("assets", {})
    mode = assets_cfg.get("mode", "local")
    sha = hashlib.sha256(data).hexdigest()[:16]
    obj_name = f"{sha}{ext}"

    if mode == "gcs" and assets_cfg.get("gcsBucket"):
        bucket = assets_cfg["gcsBucket"]
        prefix = (assets_cfg.get("gcsPrefix") or "notes").strip("/")
        project = assets_cfg.get("gcsProject") or ""
        gcs_uri = f"gs://{bucket}/{prefix}/{obj_name}"
        url = f"https://storage.googleapis.com/{bucket}/{prefix}/{obj_name}"
        if dry_run:
            return url
        with tempfile.TemporaryDirectory() as td:
            tmp_file = Path(td) / obj_name
            tmp_file.write_bytes(data)
            env = {**os.environ, "CLOUDSDK_STORAGE_CHECK_HASHES": "never"}
            cmd = ["gcloud", "storage", "cp", str(tmp_file), gcs_uri, "--quiet"]
            if project:
                cmd.append(f"--project={project}")
            subprocess.run(cmd, env=env, check=True)
        return url

    # Default zero-cloud local static asset storage (`site/assets/<sha16>.webp`)
    sub = (assets_cfg.get("localSubdir") or "assets").strip("/")
    out_dir = ROOT / "site" / sub
    if not dry_run:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / obj_name).write_bytes(data)
    return f"{sub}/{obj_name}"


def process_markdown_files(dry_run: bool = False) -> int:
    cat = kb_config.load_catalog()
    scan_dirs = [fd for fd, _, _ in kb_config.get_domain_folders(cat)] + ["flomo"]
    cache: dict[Path, str] = {}
    rewritten = 0

    for dname in scan_dirs:
        base = ROOT / dname
        if not base.exists():
            continue
        for md in sorted(base.rglob("*.md")):
            if md.name == "_index.md":
                continue
            orig = md.read_text(encoding="utf-8", errors="ignore")

            def resolve_and_store(raw_url: str) -> str:
                if is_remote(raw_url):
                    return raw_url
                clean = urllib.parse.unquote(raw_url.strip().split("#")[0].split("?")[0])
                if not clean:
                    return raw_url
                cand = (md.parent / clean).resolve()
                if not cand.is_file():
                    cand = (ROOT / clean.lstrip("/")).resolve()
                if not cand.is_file():
                    return raw_url
                if cand not in cache:
                    data, out_ext = to_webp_bytes(cand)
                    cache[cand] = store_blob(data, out_ext, dry_run=dry_run)
                return cache[cand]

            updated = MD_IMG_RE.sub(lambda m: f"{m.group(1)}{resolve_and_store(m.group(2))}{m.group(3) or ''}{m.group(4)}", orig)
            updated = HTML_IMG_RE.sub(lambda m: f"{m.group(1)}{resolve_and_store(m.group(2))}{m.group(3)}", updated)
            if updated != orig:
                rewritten += 1
                if not dry_run:
                    md.write_text(updated, encoding="utf-8")
    return rewritten


if __name__ == "__main__":
    process_markdown_files(dry_run="--dry-run" in sys.argv)
