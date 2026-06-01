#!/usr/bin/env python3
"""
Update dev-flow project state.

Primary operations on dev-flow.md (markdown source of truth).
Also syncs dev-flow.json (auxiliary metadata).
"""
import sys, os, json, re
from datetime import datetime

STATUS_ICONS = {
    "pending": "⬜",
    "in_progress": "🟡",
    "done": "✅",
    "blocked": "🚫",
    "question": "⚠️"
}
STATUS_FROM_ICON = {v: k for k, v in STATUS_ICONS.items()}
VALID_PHASES = ["understanding", "designing", "planning", "executing", "verifying", "complete"]

def load_meta(json_path):
    """Load auxiliary metadata from dev-flow.json."""
    if os.path.exists(json_path):
        with open(json_path, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"plan": [], "current_component": None, "descriptions": {}}

def save_meta(json_path, meta):
    meta["updated_at"] = datetime.now().isoformat()
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=2, ensure_ascii=False)

def read_md(md_path):
    with open(md_path, "r", encoding="utf-8") as f:
        return f.read()

def write_md(md_path, text):
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(text)

def set_status(md_text, node_name, new_status):
    """Find a heading by node name and change its status icon."""
    icon = STATUS_ICONS.get(new_status, "⬜")
    icon_chars = ''.join(STATUS_ICONS.values())
    pattern = re.compile(rf'^(#+\s+)[{icon_chars}]\s+({re.escape(node_name)})\s*$', re.MULTILINE)
    replacement = rf'\1{icon} \2'
    new_text, count = pattern.subn(replacement, md_text)
    return new_text, count > 0

def add_component(md_text, parent_name, comp_name, comp_status="pending"):
    """Add a new component under a parent heading."""
    icon = STATUS_ICONS.get(comp_status, "⬜")
    
    if parent_name is None:
        # Add at root level (after phase line, before first ##)
        new_heading = f"## {icon} {comp_name}\n"
        # Insert before first ## or at end
        match = re.search(r'^## ', md_text, re.MULTILINE)
        if match:
            idx = match.start()
            return md_text[:idx] + new_heading + md_text[idx:], True
        else:
            return md_text.rstrip() + f"\n{new_heading}\n", True
    else:
        # Add under specific parent heading
        # Find the parent heading line
        icon_chars = ''.join(STATUS_ICONS.values())
        parent_pattern = re.compile(rf'^(#+)\s+[{icon_chars}]\s+({re.escape(parent_name)})\s*$', re.MULTILINE)
        m = parent_pattern.search(md_text)
        if not m:
            return md_text, False
        
        parent_hashes = m.group(1)
        parent_end = m.end()
        child_depth = len(parent_hashes) + 1
        child_prefix = '#' * child_depth
        new_heading = f"{child_prefix} {icon} {comp_name}\n"
        
        # Find next heading at same or higher level to know where to insert
        # Look for next heading with level <= parent level (not counting the parent itself)
        rest = md_text[parent_end:]
        next_heading = re.search(rf'^(#' + '{' + f'1,{child_depth}' + '}' + r'})\s', rest, re.MULTILINE)
        if next_heading:
            insert_pos = parent_end + next_heading.start()
            return md_text[:insert_pos] + new_heading + md_text[insert_pos:], True
        else:
            # No subsequent headings - append at end
            return md_text.rstrip() + f"\n{new_heading}\n", True

def set_phase(md_text, new_phase):
    """Update the phase line in markdown."""
    phase_emoji = {
        "understanding": "🔍", "designing": "🏗️", "planning": "📋",
        "executing": "🚀", "verifying": "✅", "complete": "🎉"
    }
    emoji = phase_emoji.get(new_phase, "❓")
    new_line = f"*状态: {emoji} {new_phase}*"
    pattern = re.compile(r'^\*状态:.*$', re.MULTILINE)
    new_text, count = pattern.subn(new_line, md_text)
    return new_text, count > 0

def usage():
    print("""Usage: python update.py <project_dir> <action> [args...]

Primary data source: dev-flow.md (markdown)
Auxiliary metadata: dev-flow.json

Actions:
  status <node_name> <status>  - Set node status (pending|in_progress|done|blocked|question)
  add <parent_name> <comp_name> [status]  - Add component (use 'root' for top-level)
  phase <phase>                 - Set phase (understanding|designing|planning|executing|verifying|complete)
  plan <plan_json>              - Set implementation plan (JSON array, saved to json)
  current <node_name>           - Set current working component (saved to json)
  descriptions <json>           - Set descriptions dict (saved to json)

Examples:
  python update.py . status 登录 done
  python update.py . add root "支付模块"
  python update.py . add "用户认证" "JWT认证" in_progress
  python update.py . phase executing
  python update.py . plan '[{"task":"...","component":"login","order":1}]'
""")
    sys.exit(1)

def main():
    if len(sys.argv) < 3:
        usage()

    proj_dir = sys.argv[1]
    action = sys.argv[2]
    
    md_path = os.path.join(proj_dir, "dev-flow.md")
    json_path = os.path.join(proj_dir, "dev-flow.json")

    if not os.path.exists(md_path):
        print(f"❌ dev-flow.md not found in {proj_dir}")
        print("   Run: python scripts/init.py '项目名'")
        sys.exit(1)

    md_text = read_md(md_path)
    meta = load_meta(json_path) if os.path.exists(json_path) else {}
    changed = False

    if action == "status":
        if len(sys.argv) < 5:
            usage()
        node_name = sys.argv[3]
        status = sys.argv[4]
        if status not in STATUS_ICONS:
            print(f"❌ Invalid status: {status}. Valid: {', '.join(STATUS_ICONS.keys())}")
            sys.exit(1)
        md_text, ok = set_status(md_text, node_name, status)
        if not ok:
            print(f"❌ Node '{node_name}' not found in dev-flow.md")
            sys.exit(1)
        changed = True
        print(f"{STATUS_ICONS[status]} {node_name} → {status}")

    elif action == "add":
        if len(sys.argv) < 5:
            usage()
        parent_name = sys.argv[3] if sys.argv[3] != "root" else None
        comp_name = sys.argv[4]
        comp_status = sys.argv[5] if len(sys.argv) > 5 else "pending"
        md_text, ok = add_component(md_text, parent_name, comp_name, comp_status)
        if not ok:
            print(f"❌ Parent '{sys.argv[3]}' not found in dev-flow.md")
            sys.exit(1)
        changed = True
        icon = STATUS_ICONS.get(comp_status, "⬜")
        print(f"{icon} Added: {comp_name}")

    elif action == "phase":
        if len(sys.argv) < 4:
            usage()
        phase = sys.argv[3]
        if phase not in VALID_PHASES:
            print(f"❌ Invalid phase: {phase}. Valid: {', '.join(VALID_PHASES)}")
            sys.exit(1)
        md_text, ok = set_phase(md_text, phase)
        if not ok:
            print("❌ Could not update phase in dev-flow.md")
            sys.exit(1)
        changed = True
        if meta:
            meta["phase"] = phase
        print(f"📌 Phase → {phase}")

    elif action == "plan":
        if len(sys.argv) < 4:
            usage()
        plan_data = json.loads(sys.argv[3])
        meta["plan"] = plan_data
        save_meta(json_path, meta)
        print(f"📋 Plan set ({len(plan_data)} items)")
        return  # plan lives only in json, no md change needed

    elif action == "current":
        if len(sys.argv) < 4:
            usage()
        node_name = sys.argv[3]
        meta["current_component"] = None if node_name == "none" else node_name
        save_meta(json_path, meta)
        print(f"🎯 Current → {meta['current_component']}")
        return

    elif action == "descriptions":
        if len(sys.argv) < 4:
            usage()
        desc_data = json.loads(sys.argv[3])
        meta["descriptions"] = desc_data
        save_meta(json_path, meta)
        print(f"📝 Descriptions updated")
        return

    else:
        print(f"❌ Unknown action: {action}")
        usage()

    if changed:
        write_md(md_path, md_text)
    
    if meta:
        save_meta(json_path, meta)

if __name__ == "__main__":
    main()
