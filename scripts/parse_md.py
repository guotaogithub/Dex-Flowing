#!/usr/bin/env python3
"""
Parse dev-flow.md (structured markdown) to extract component tree, statuses, and phase.
The markdown is the SOURCE OF TRUTH for the component hierarchy.
"""
import sys, os, json, re

STATUS_MAP = {
    "⬜": "pending",
    "🟡": "in_progress",
    "✅": "done",
    "🚫": "blocked",
    "⚠️": "question"
}
ICON_PATTERN = re.compile(r'^([⬜🟡✅🚫⚠️])\s+(.+)$')

def parse_markdown(md_text):
    """Parse structured markdown into component tree + metadata."""
    lines = md_text.strip().split('\n')
    components = []
    phase = None
    current_comp = None
    stack = []  # [(depth, component_dict)]

    for line in lines:
        line = line.rstrip()
        if not line:
            continue

        # Phase line: *状态: 🚀 executing*
        if line.startswith('*状态:'):
            m = re.search(r'([a-z_]+)', line)
            if m:
                phase = m.group(1)
            continue

        # Current component: *当前: xxx*
        if line.startswith('*当前:'):
            m = re.search(r'\*\*当前:\*\*\s*(.+)', line)
            if not m:
                m = re.search(r'当前:\s*(.+)', line)
            if m:
                current_comp = m.group(1).strip()
            continue

        # Heading: ## ⬜ Module Name
        heading_match = re.match(r'^(#{2,6})\s+(.*)', line)
        if not heading_match:
            continue

        hashes = heading_match.group(1)
        content = heading_match.group(2)
        depth = len(hashes)  # 2 = top-level module, 3 = sub-component, etc.

        # Parse icon + name
        icon_match = ICON_PATTERN.match(content)
        if not icon_match:
            continue

        icon = icon_match.group(1)
        name = icon_match.group(2)
        status = STATUS_MAP.get(icon, "pending")

        # Extract description (next non-heading, non-empty lines until next heading)
        # For now, description is not extracted from md - it lives in json metadata

        comp = {
            "name": name,
            "status": status,
            "children": []
        }
        
        # Generate id from name (slug)
        comp["id"] = re.sub(r'[^a-zA-Z0-9\u4e00-\u9fff_-]', '-', name.lower()).strip('-')

        # Find parent
        while stack and stack[-1][0] >= depth:
            stack.pop()

        if depth == 2:
            # Root-level module
            components.append(comp)
            stack = [(depth, comp)]
        elif stack:
            # Child of last node at depth-1
            parent = stack[-1][1]
            parent["children"].append(comp)
            stack.append((depth, comp))
        else:
            # Orphan (should not happen with valid md)
            components.append(comp)
            stack = [(depth, comp)]

    return {
        "components": components,
        "phase": phase,
        "current_component": current_comp
    }

def main():
    if len(sys.argv) < 2:
        print("Usage: python parse_md.py <dev-flow.md> [--json]")
        sys.exit(1)

    md_path = sys.argv[1]
    output_json = "--json" in sys.argv

    with open(md_path, "r", encoding="utf-8") as f:
        md_text = f.read()

    result = parse_markdown(md_text)

    if output_json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        # Print summary
        def count_nodes(comps):
            total = 0
            by_status = {}
            for c in comps:
                total += 1
                s = c.get("status", "pending")
                by_status[s] = by_status.get(s, 0) + 1
                if c.get("children"):
                    ct, cb = count_nodes(c["children"])
                    total += ct
                    for k, v in cb.items():
                        by_status[k] = by_status.get(k, 0) + v
            return total, by_status

        total, by_status = count_nodes(result["components"])
        print(f"Phase: {result['phase']}")
        print(f"Current: {result['current_component']}")
        print(f"Nodes: {total}")
        for s, icon in [("done","✅"),("in_progress","🟡"),("pending","⬜"),("blocked","🚫"),("question","⚠️")]:
            if s in by_status:
                print(f"  {icon} {s}: {by_status[s]}")

if __name__ == "__main__":
    main()
