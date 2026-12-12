#!/usr/bin/env python3
"""Offline desktop launcher for Godot Engine Khmer documentation.

Starts a local HTTP server bound to 127.0.0.1 on an ephemeral port, serves the
bundled Sphinx `html/` directory (avoiding file:// CORS errors for searchtools.js
and local web fonts), opens Microsoft Edge in app mode (or the system default
browser), and shuts down cleanly when the viewer exits.
"""

from __future__ import annotations

import argparse
import functools
import http.server
import mimetypes
import os
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time
import webbrowser
from pathlib import Path


APP_TITLE = "Godot Docs Khmer"


def _show_error(message: str) -> None:
    """Display an error message on stderr and, on Windows GUI mode, a dialog."""
    if sys.stderr is not None:
        print(f"[{APP_TITLE}] Error: {message}", file=sys.stderr)
    if sys.platform == "win32":
        try:
            import ctypes

            ctypes.windll.user32.MessageBoxW(None, message, APP_TITLE, 0x10)
        except Exception:
            pass


def resolve_html_dir(explicit_dir: str | None = None) -> Path:
    """Locate the bundled Sphinx HTML documentation directory."""
    candidates: list[Path] = []
    if explicit_dir:
        candidates.append(Path(explicit_dir).expanduser().resolve())

    if getattr(sys, "frozen", False):
        exe_dir = Path(sys.executable).resolve().parent
        candidates.append(exe_dir / "html")
        meipass = getattr(sys, "_MEIPASS", None)
        if meipass:
            candidates.append(Path(meipass) / "html")

    script_dir = Path(__file__).resolve().parent
    candidates.extend(
        [
            script_dir / "html",
            script_dir.parent.parent / "_build" / "html",
            Path.cwd() / "html",
        ]
    )

    for candidate in candidates:
        if (candidate / "index.html").is_file():
            return candidate

    searched = "\n  - ".join(str(c) for c in candidates)
    raise FileNotFoundError(
        f"Could not locate documentation 'html/index.html'. Searched:\n  - {searched}"
    )


class DocsRequestHandler(http.server.SimpleHTTPRequestHandler):
    """HTTP handler with reliable MIME types, silent logging, and 404 support."""

    extensions_map = {
        **http.server.SimpleHTTPRequestHandler.extensions_map,
        ".html": "text/html; charset=utf-8",
        ".htm": "text/html; charset=utf-8",
        ".js": "application/javascript; charset=utf-8",
        ".mjs": "application/javascript; charset=utf-8",
        ".css": "text/css; charset=utf-8",
        ".json": "application/json; charset=utf-8",
        ".svg": "image/svg+xml",
        ".png": "image/png",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".webp": "image/webp",
        ".gif": "image/gif",
        ".ico": "image/x-icon",
        ".woff": "font/woff",
        ".woff2": "font/woff2",
        ".ttf": "font/ttf",
        ".otf": "font/otf",
        ".wasm": "application/wasm",
    }

    def __init__(
        self,
        *args: object,
        directory: str | None = None,
        verbose: bool = False,
        on_activity: threading.Event | None = None,
        **kwargs: object,
    ) -> None:
        self._verbose = verbose
        self._on_activity = on_activity
        super().__init__(*args, directory=directory, **kwargs)  # type: ignore[arg-type]

    def guess_type(self, path: str) -> str:
        base, ext = os.path.splitext(path)
        ext_lower = ext.lower()
        if ext_lower in self.extensions_map:
            return self.extensions_map[ext_lower]
        guessed, _ = mimetypes.guess_type(path)
        return guessed or "application/octet-stream"

    def end_headers(self) -> None:
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()

    def do_GET(self) -> None:
        if self._on_activity is not None:
            self._on_activity.set()
        super().do_GET()

    def send_error(self, code: int, message: str | None = None, explain: str | None = None) -> None:
        if code == 404 and self.directory:
            custom_404 = Path(self.directory) / "404.html"
            if custom_404.is_file():
                body = custom_404.read_bytes()
                self.send_response(404)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
                return
        super().send_error(code, message, explain)

    def log_message(self, format: str, *args: object) -> None:
        if self._verbose and sys.stderr is not None:
            super().log_message(format, *args)


def find_msedge() -> str | None:
    """Locate Microsoft Edge executable on Windows (or PATH)."""
    in_path = shutil.which("msedge") or shutil.which("msedge.exe")
    if in_path:
        return in_path

    if sys.platform != "win32":
        return None

    env_paths = [
        os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)"),
        os.environ.get("ProgramFiles", r"C:\Program Files"),
        os.environ.get("LocalAppData", ""),
    ]
    for base in env_paths:
        if not base:
            continue
        candidate = Path(base) / "Microsoft" / "Edge" / "Application" / "msedge.exe"
        if candidate.is_file():
            return str(candidate)
    return None


def launch_viewer(url: str, verbose: bool = False) -> tuple[subprocess.Popen[bytes] | None, tempfile.TemporaryDirectory[str] | None]:
    """Open the documentation URL in Microsoft Edge app mode or default browser."""
    msedge = find_msedge()
    if msedge:
        profile_dir = tempfile.TemporaryDirectory(prefix="godot-docs-khmer-")
        cmd = [
            msedge,
            f"--app={url}",
            f"--user-data-dir={profile_dir.name}",
            "--no-first-run",
            "--no-default-browser-check",
        ]
        if verbose and sys.stderr is not None:
            print(f"[{APP_TITLE}] Launching Edge: {' '.join(cmd)}", file=sys.stderr)
        try:
            proc = subprocess.Popen(
                cmd,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            return proc, profile_dir
        except OSError:
            profile_dir.cleanup()

    if verbose and sys.stderr is not None:
        print(f"[{APP_TITLE}] Falling back to default browser: {url}", file=sys.stderr)
    webbrowser.open(url, new=1)
    return None, None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Offline launcher for Godot Docs Khmer")
    parser.add_argument("--docs-dir", help="Path to the Sphinx html/ directory")
    parser.add_argument("--verbose", action="store_true", help="Enable server request logging")
    parser.add_argument(
        "--no-browser",
        action="store_true",
        help="Start the local server without launching a browser (for testing)",
    )
    args = parser.parse_args(argv)

    verbose = args.verbose or os.environ.get("GODOT_DOCS_DEBUG") == "1"

    try:
        html_dir = resolve_html_dir(args.docs_dir)
    except FileNotFoundError as exc:
        _show_error(str(exc))
        return 1

    activity_event = threading.Event()
    handler = functools.partial(
        DocsRequestHandler,
        directory=str(html_dir),
        verbose=verbose,
        on_activity=activity_event,
    )

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    server.daemon_threads = True
    port = server.server_address[1]
    url = f"http://127.0.0.1:{port}/index.html"

    stop_event = threading.Event()

    def _handle_signal(_signum: int, _frame: object) -> None:
        stop_event.set()

    for sig in (signal.SIGINT, signal.SIGTERM):
        try:
            signal.signal(sig, _handle_signal)
        except (ValueError, OSError):
            pass

    server_thread = threading.Thread(target=server.serve_forever, daemon=True)
    server_thread.start()

    if verbose and sys.stderr is not None:
        print(f"[{APP_TITLE}] Serving {html_dir} at {url}", file=sys.stderr)

    proc: subprocess.Popen[bytes] | None = None
    profile_dir: tempfile.TemporaryDirectory[str] | None = None

    try:
        if args.no_browser:
            while not stop_event.is_set():
                stop_event.wait(0.5)
        else:
            start_time = time.monotonic()
            proc, profile_dir = launch_viewer(url, verbose=verbose)
            if proc is not None:
                while proc.poll() is None and not stop_event.is_set():
                    stop_event.wait(0.3)
                # If Edge handed off to an existing process and exited immediately,
                # keep serving while requests arrive or until interrupted.
                elapsed = time.monotonic() - start_time
                if proc.returncode == 0 and elapsed < 1.5 and not stop_event.is_set():
                    idle_timeout = 1800.0
                    last_active = time.monotonic()
                    while not stop_event.is_set():
                        if activity_event.is_set():
                            activity_event.clear()
                            last_active = time.monotonic()
                        if time.monotonic() - last_active > idle_timeout:
                            break
                        stop_event.wait(1.0)
            else:
                # Default browser fallback: stay alive until interrupted or idle.
                idle_timeout = 1800.0
                last_active = time.monotonic()
                while not stop_event.is_set():
                    if activity_event.is_set():
                        activity_event.clear()
                        last_active = time.monotonic()
                    if time.monotonic() - last_active > idle_timeout:
                        break
                    stop_event.wait(1.0)
    except KeyboardInterrupt:
        pass
    finally:
        server.shutdown()
        server.server_close()
        if proc is not None and proc.poll() is None:
            proc.terminate()
        if profile_dir is not None:
            profile_dir.cleanup()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
