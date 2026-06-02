#!/usr/bin/env python3
"""Open dex-flowing.html in the default browser via file:// URL."""
import os
import sys
import webbrowser
from urllib.parse import quote
from pathlib import Path


def main():
    if len(sys.argv) < 2:
        print("Usage: python serve.py <project_dir>", flush=True)
        sys.exit(1)

    proj_dir = os.path.abspath(sys.argv[1])
    html_path = os.path.join(proj_dir, "dex-flowing.html")

    if not os.path.exists(html_path):
        print(f"\u274c dex-flowing.html not found in {proj_dir}", flush=True)
        print("   Run: python scripts/render.py dex-flowing.json", flush=True)
        sys.exit(1)

    file_url = Path(html_path).as_uri()
    webbrowser.open(file_url)
    print(f"\U0001f9ed Dex-Flowing \u2192 {file_url}", flush=True)


if __name__ == "__main__":
    main()
