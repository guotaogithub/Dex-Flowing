#!/usr/bin/env python3
"""Initialize a new dex-flowing project. Creates dex-flowing.md only."""
import sys, os

MD_TEMPLATE = """# 📦 {project_name}

*状态: 🔍 understanding*
*当前: none*

"""

def usage():
    print("Usage: python init.py <project_name> [output_dir]")
    sys.exit(1)

def main():
    if len(sys.argv) < 2: usage()
    name = sys.argv[1]
    outdir = sys.argv[2] if len(sys.argv) > 2 else "."
    md_path = os.path.join(outdir, "dex-flowing.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(MD_TEMPLATE.format(project_name=name))
    print(f"✅ {md_path}  (主数据源)")

if __name__ == "__main__": main()
