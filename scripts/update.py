#!/usr/bin/env python3
"""Update dev-flow.json state: set component status, add components, update phase."""
import json, sys, os
from datetime import datetime

STATUSES = {"pending", "in_progress", "done", "blocked", "question"}
STATUS_ICONS = {
    "pending": "⬜",
    "in_progress": "🟡",
    "done": "✅",
    "blocked": "🚫",
    "question": "⚠️"
}

def find_node(components, node_id):
    """Recursively find a node by id."""
    for c in components:
        if c.get("id") == node_id:
            return c
        if "children" in c:
            found = find_node(c["children"], node_id)
            if found:
                return found
    return None

def find_parent(components, node_id, parent=None):
    """Find parent of a node."""
    for c in components:
        if c.get("id") == node_id:
            return parent
        if "children" in c:
            found = find_parent(c["children"], node_id, c)
            if found:
                return found
    return None

def set_status(state, node_id, status):
    """Set status of a component node."""
    node = find_node(state["components"], node_id)
    if node:
        node["status"] = status
        return True
    return False

def add_component(state, parent_id, comp):
    """Add a component under parent_id, or at root if parent_id is None."""
    if parent_id is None:
        state["components"].append(comp)
        return True
    parent = find_node(state["components"], parent_id)
    if parent:
        parent.setdefault("children", []).append(comp)
        return True
    return False

def set_phase(state, phase):
    valid = {"understanding", "designing", "planning", "executing", "verifying", "complete"}
    if phase in valid:
        state["phase"] = phase
        return True
    return False

def usage():
    print("""Usage: python update.py <state_file> <action> [args...]

Actions:
  status <node_id> <status>     - Set node status (pending|in_progress|done|blocked|question)
  add <parent_id> <comp_json>   - Add component under parent (use 'root' for top-level)
  phase <phase>                  - Set project phase (understanding|designing|planning|executing|verifying|complete)
  current <node_id>              - Set current working component
  plan <plan_json>               - Set implementation plan (JSON array)

Examples:
  python update.py dev-flow.json status user-auth done
  python update.py dev-flow.json add root '{"id":"order","name":"订单模块","status":"pending"}'
  python update.py dev-flow.json phase execute
""")
    sys.exit(1)

def main():
    if len(sys.argv) < 3:
        usage()

    state_file = sys.argv[1]
    action = sys.argv[2]

    with open(state_file, "r", encoding="utf-8") as f:
        state = json.load(f)

    if action == "status":
        if len(sys.argv) < 5:
            usage()
        node_id = sys.argv[3]
        status = sys.argv[4]
        if status not in STATUSES:
            print(f"❌ Invalid status: {status}. Valid: {', '.join(STATUSES)}")
            sys.exit(1)
        if not set_status(state, node_id, status):
            print(f"❌ Node '{node_id}' not found")
            sys.exit(1)
        icon = STATUS_ICONS.get(status, "?")
        print(f"{icon} {node_id} → {status}")

    elif action == "add":
        if len(sys.argv) < 5:
            usage()
        parent_id = sys.argv[3] if sys.argv[3] != "root" else None
        comp = json.loads(sys.argv[4])
        comp.setdefault("status", "pending")
        if "name" not in comp:
            comp["name"] = comp["id"]
        if not add_component(state, parent_id, comp):
            print(f"❌ Parent '{sys.argv[3]}' not found")
            sys.exit(1)
        print(f"➕ Added {comp['id']}")

    elif action == "phase":
        if len(sys.argv) < 4:
            usage()
        phase = sys.argv[3]
        if not set_phase(state, phase):
            print(f"❌ Invalid phase: {phase}")
            sys.exit(1)
        print(f"📌 Phase → {phase}")

    elif action == "current":
        if len(sys.argv) < 4:
            usage()
        node_id = sys.argv[3]
        if node_id == "none":
            state["current_component"] = None
        else:
            if not find_node(state["components"], node_id):
                print(f"❌ Node '{node_id}' not found")
                sys.exit(1)
            state["current_component"] = node_id
        print(f"🎯 Current → {state['current_component']}")

    elif action == "plan":
        if len(sys.argv) < 4:
            usage()
        plan_data = json.loads(sys.argv[3])
        state["plan"] = plan_data
        print(f"📋 Plan set ({len(plan_data)} items)")

    else:
        print(f"❌ Unknown action: {action}")
        usage()

    state["updated_at"] = datetime.now().isoformat()

    with open(state_file, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2, ensure_ascii=False)

if __name__ == "__main__":
    main()
