#!/usr/bin/env python3
"""Initialize a new dev-flow project state file."""
import json, sys, os
from datetime import datetime

SCHEMA = {
    "$schema": "dev-flow/v1",
    "project_name": "",
    "created_at": "",
    "updated_at": "",
    "phase": "understanding",
    "components": [],
    "plan": [],
    "current_component": None
}

def usage():
    print("Usage: python init.py <project_name> [output_dir]")
    print("  Creates dev-flow.json in output_dir (default: current dir)")
    sys.exit(1)

def main():
    if len(sys.argv) < 2:
        usage()
    
    name = sys.argv[1]
    outdir = sys.argv[2] if len(sys.argv) > 2 else "."
    outpath = os.path.join(outdir, "dev-flow.json")
    
    state = dict(SCHEMA)
    state["project_name"] = name
    state["created_at"] = datetime.now().isoformat()
    state["updated_at"] = state["created_at"]
    
    with open(outpath, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2, ensure_ascii=False)
    
    print(f"✅ Created {outpath}")

if __name__ == "__main__":
    main()
