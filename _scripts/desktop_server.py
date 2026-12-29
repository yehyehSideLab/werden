#!/usr/bin/env python3
"""Local Desktop Server & Instant Archiver (http://127.0.0.1:8765).

Serves `site/` locally and exposes local Markdown / Flomo archiving APIs:
  - `GET  /api/ping`
  - `POST /api/pick-path`
  - `POST /api/archive-path`
  - `POST /api/archive-upload`
  - `POST /api/flomo-memo`
"""
from __future__ import annotations
import argparse, http.server, json, subprocess, sys, threading, urllib.parse
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parent
SITE_DIR = ROOT / "site"

sys.path.insert(0, str(SCRIPT_DIR))
import archive_note
import build_site
import kb_config
import refresh_indexes
import verify_release

LOCAL_LOCK = threading.Lock()
ALLOWED_LOCAL_ORIGINS = {
    "http://127.0.0.1:8765",
    "http://localhost:8765",
    "http://127.0.0.1",
    "http://localhost",
}


def rebuild_local() -> None:
    build_site.build()
    refresh_indexes.refresh()
    verify_release.main()


class KBDesktopHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(SITE_DIR), **kwargs)

    def _is_trusted_local_origin(self) -> bool:
        origin = (self.headers.get("Origin") or "").strip().rstrip("/")
        if not origin:
            return True
        return origin in ALLOWED_LOCAL_ORIGINS or origin.startswith(("http://127.0.0.1:", "http://localhost:"))

    def end_headers(self):
        self.send_header("Cache-Control", "no-store, max-age=0")
        origin = (self.headers.get("Origin") or "").strip().rstrip("/")
        if origin and (origin in ALLOWED_LOCAL_ORIGINS or origin.startswith(("http://127.0.0.1:", "http://localhost:"))):
            self.send_header("Access-Control-Allow-Origin", origin)
            self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
            self.send_header("Access-Control-Allow-Headers", "Content-Type")
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(204)
        self.end_headers()

    def send_json(self, code: int, payload: dict):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def read_json_body(self) -> dict:
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length) if length > 0 else b"{}"
        return json.loads(raw.decode("utf-8"))

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/api/ping":
            cfg = kb_config.load_config()
            return self.send_json(200, {
                "ok": True,
                "desktop": True,
                "ownerName": cfg["ownerName"],
                "sync": {"syncing": False, "lastError": "", "githubSynced": True, "gcsSynced": True},
            })
        return super().do_GET()

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        if not self._is_trusted_local_origin():
            return self.send_json(403, {"ok": False, "error": "Cross-origin local API access denied"})
        try:
            payload = self.read_json_body()
            if parsed.path == "/api/pick-path":
                if sys.platform != "darwin":
                    return self.send_json(200, {"cancelled": True, "reason": "Finder picker is macOS-only; paste path or drag files."})
                mode = payload.get("mode", "file")
                osa = (
                    'POSIX path of (choose folder with prompt "选择要归档的文件夹")'
                    if mode == "folder"
                    else 'POSIX path of (choose file with prompt "选择要归档的 Markdown 文件")'
                )
                res = subprocess.run(["osascript", "-e", osa], capture_output=True, text=True)
                if res.returncode != 0:
                    return self.send_json(200, {"cancelled": True})
                return self.send_json(200, {"cancelled": False, "path": res.stdout.strip()})

            if parsed.path == "/api/update-owner":
                new_name = str(payload.get("ownerName") or "").strip()
                if not new_name or len(new_name) > 32:
                    raise ValueError("署名长度需在 1–32 个字符之间")
                with LOCAL_LOCK:
                    cfg = kb_config.load_config()
                    cfg["ownerName"] = new_name
                    kb_config.CONFIG_PATH.write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
                    rebuild_local()
                return self.send_json(200, {"ok": True, "ownerName": new_name})

            if parsed.path == "/api/flomo-memo":
                with LOCAL_LOCK:
                    res = archive_note.append_flomo_memo(payload.get("content", ""), tag=payload.get("tag", "auto"))
                    rebuild_local()
                return self.send_json(200, {
                    "ok": True,
                    "memo": {"date": res["timestamp"], "tag": res["tag"], "chars": len(payload.get("content", ""))},
                    "sync": "已写入本地仓库",
                })

            if parsed.path == "/api/archive-path":
                target_p = payload.get("localPath") or payload.get("path") or ""
                force_fl = bool(payload.get("forceFlomo")) or (payload.get("dest") == "flomo")
                with LOCAL_LOCK:
                    items = archive_note.archive_local_target(
                        target_p,
                        force_flomo=force_fl,
                        delete_source=bool(payload.get("deleteSource")),
                    )
                    rebuild_local()
                return self.send_json(200, {
                    "ok": True,
                    "items": [{**it, "destDir": it["relPath"]} for it in items],
                    "archived": items,
                    "imagesUploaded": sum(it.get("images", 0) for it in items),
                    "sync": "已归档至本地仓库",
                })

            if parsed.path == "/api/archive-upload":
                raw_files = payload.get("files", [])
                norm_files = [{"name": f.get("name", "note.md"), "dataBase64": f.get("dataBase64") or f.get("base64") or ""} for f in raw_files]
                force_fl = bool(payload.get("forceFlomo")) or (payload.get("dest") == "flomo")
                with LOCAL_LOCK:
                    items = archive_note.archive_uploaded_bundle(norm_files, force_flomo=force_fl)
                    rebuild_local()
                return self.send_json(200, {
                    "ok": True,
                    "items": [{**it, "destDir": it["relPath"]} for it in items],
                    "archived": items,
                    "imagesUploaded": sum(it.get("images", 0) for it in items),
                    "sync": "已归档至本地仓库",
                })

            return self.send_json(404, {"ok": False, "error": "Unknown API endpoint"})
        except Exception as exc:
            return self.send_json(400, {"ok": False, "error": str(exc)})


def main() -> None:
    ap = argparse.ArgumentParser(description="Start local desktop server for your personal knowledge base.")
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--host", default="127.0.0.1")
    args = ap.parse_args()

    if not (SITE_DIR / "index.html").exists():
        rebuild_local()
    cfg = kb_config.load_config()
    srv = http.server.ThreadingHTTPServer((args.host, args.port), KBDesktopHandler)
    print(f"[{cfg['ownerName']}] Local server running at http://{args.host}:{args.port}/")
    srv.serve_forever()


if __name__ == "__main__":
    main()
