#!/usr/bin/env python3
"""Serve dev-flow.html via HTTP. Prints URL for browser opening."""
import http.server
import os
import sys
import socket

def find_free_port(start=8765):
    for port in range(start, start + 100):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            if s.connect_ex(('127.0.0.1', port)) != 0:
                return port
    return start

def main():
    if len(sys.argv) < 2:
        print("Usage: python serve.py <project_dir>", flush=True)
        sys.exit(1)

    proj_dir = os.path.abspath(sys.argv[1])
    html_path = os.path.join(proj_dir, "dev-flow.html")

    if not os.path.exists(html_path):
        print(f"❌ dev-flow.html not found in {proj_dir}", flush=True)
        print("   Run: python scripts/render.py dev-flow.json", flush=True)
        sys.exit(1)

    port = find_free_port()

    class Handler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=proj_dir, **kwargs)
        def log_message(self, format, *args):
            pass

    server = http.server.HTTPServer(('127.0.0.1', port), Handler)
    url = f"http://127.0.0.1:{port}/dev-flow.html"

    print(f"🧭 Dev-Flow → {url}", flush=True)
    print(f"   Open this URL in your browser", flush=True)
    print(f"   Press Ctrl+C to stop", flush=True)

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n👋 Stopped", flush=True)
        server.shutdown()

if __name__ == "__main__":
    main()
