#!/usr/bin/env python3
"""
Parse dex-flowing.md to extract component tree, statuses,
phase, plan, descriptions, and current component.
"""
import sys, os, json, re

STATUS_MAP = {"⬜":"pending","🟡":"in_progress","✅":"done","🚫":"blocked","⚠️":"question"}
ICON_PATTERN = re.compile(r'^([⬜🟡✅🚫⚠️])\s+(.+)$')
PLAN_RE = re.compile(r'<!--\s*dex-flowing-plan\s*\n(.*?)\n\s*-->', re.DOTALL)
DESC_RE = re.compile(r'<!--\s*dex-flowing-desc\s*\n(.*?)\n\s*-->', re.DOTALL)

def parse_markdown(md_text):
    lines = md_text.strip().split('\n')
    components = []
    phase = None
    project_name = None
    current_comp = None
    stack = []

    for line in lines:
        line = line.rstrip()
        if not line: continue
        if line.startswith('# 📦 '):
            m = re.search(r'^# 📦 (.+)', line)
            if m: project_name = m.group(1)
            continue
        if line.startswith('*状态:'):
            m = re.search(r'([a-z_]+)', line)
            if m: phase = m.group(1)
            continue
        if line.startswith('*当前:'):
            m = re.search(r'当前:\s*(.+?)\s*\**$', line)
            if m: current_comp = m.group(1).strip()
            continue
        hm = re.match(r'^(#{2,6})\s+(.*)', line)
        if not hm: continue
        depth = len(hm.group(1))
        im = ICON_PATTERN.match(hm.group(2))
        if not im: continue
        name = im.group(2)
        status = STATUS_MAP.get(im.group(1), "pending")
        comp = {"name": name, "status": status, "children": []}
        comp["id"] = re.sub(r'[^a-zA-Z0-9一-鿿_-]', '-', name.lower()).strip('-')
        while stack and stack[-1][0] >= depth: stack.pop()
        if depth == 2: components.append(comp); stack = [(depth, comp)]
        elif stack: stack[-1][1]["children"].append(comp); stack.append((depth, comp))
        else: components.append(comp); stack = [(depth, comp)]

    plan_m = PLAN_RE.search(md_text)
    plan = json.loads(plan_m.group(1)) if plan_m else []
    desc_m = DESC_RE.search(md_text)
    descriptions = json.loads(desc_m.group(1)) if desc_m else {}

    return {"components":components,"phase":phase,"current_component":current_comp,
            "project_name":project_name,"plan":plan,"descriptions":descriptions}

def main():
    if len(sys.argv) < 2:
        print("Usage: python parse_md.py <dex-flowing.md> [--json]")
        sys.exit(1)
    with open(sys.argv[1], "r") as f: md_text = f.read()
    result = parse_markdown(md_text)
    if "--json" in sys.argv:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        def count_nodes(comps):
            total, bs = 0, {}
            for c in comps:
                total += 1
                s = c.get("status","pending"); bs[s] = bs.get(s,0) + 1
                if c.get("children"):
                    ct, cb = count_nodes(c["children"]); total += ct
                    for k,v in cb.items(): bs[k] = bs.get(k,0) + v
            return total, bs
        total, bs = count_nodes(result["components"])
        print(f"Project: {result['project_name']}\nPhase: {result['phase']}\nCurrent: {result['current_component']}\nNodes: {total}")
        for s,icon in [("done","✅"),("in_progress","🟡"),("pending","⬜")]:
            if s in bs: print(f"  {icon} {s}: {bs[s]}")
        if result["plan"]: print(f"Plan items: {len(result['plan'])}")

if __name__ == "__main__": main()
