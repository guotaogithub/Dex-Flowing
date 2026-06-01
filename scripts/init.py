#!/usr/bin/env python3
"""
Initialize a new dev-flow project.

Creates two files:
  dev-flow.md   - PRIMARY: structured markdown (source of truth, human-editable)
  dev-flow.json - AUXILIARY: metadata (plan, timestamps, descriptions)
"""
import json, sys, os
from datetime import datetime

MD_TEMPLATE = """# 📦 {project_name}

*状态: 🔍 understanding*

"""

JSON_TEMPLATE = {
    "$schema": "dev-flow/v1",
    "project_name": "",
    "created_at": "",
    "updated_at": "",
    "phase": "understanding",
    "plan": [],
    "current_component": None,
    "descriptions": {}
}

def usage():
    print("Usage: python init.py <project_name> [output_dir]")
    print("  Creates dev-flow.md (primary) + dev-flow.json (metadata) in output_dir")
    sys.exit(1)

def main():
    if len(sys.argv) < 2:
        usage()
    
    name = sys.argv[1]
    outdir = sys.argv[2] if len(sys.argv) > 2 else "."

    # 1. Create dev-flow.md (PRIMARY data source)
    md_text = MD_TEMPLATE.format(project_name=name)
    md_path = os.path.join(outdir, "dev-flow.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md_text)
    print(f"✅ {md_path}  (主数据源)")

    # 2. Create dev-flow.json (AUXILIARY metadata)
    meta = dict(JSON_TEMPLATE)
    meta["project_name"] = name
    meta["created_at"] = datetime.now().isoformat()
    meta["updated_at"] = meta["created_at"]

    json_path = os.path.join(outdir, "dev-flow.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=2, ensure_ascii=False)
    print(f"✅ {json_path}  (辅助元数据)")

if __name__ == "__main__":
    main()
