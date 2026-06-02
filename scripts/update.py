#!/usr/bin/env python3
"""
Update dex-flowing project state.
All operations on dex-flowing.md (sole source of truth).
"""
import sys, os, json, re

STATUS_ICONS = {
    "pending": "\u2b1c", "in_progress": "\U0001f7e1", "done": "\u2705",
    "blocked": "\U0001f6ab", "question": "\u26a0\ufe0f"
}
VALID_PHASES = ["understanding", "requirements", "designing", "planning", "executing", "verifying", "complete"]

PLAN_BLOCK_RE = re.compile(r'<!--\s*dex-flowing-plan\s*\n.*?\n\s*-->', re.DOTALL)
DESC_BLOCK_RE = re.compile(r'<!--\s*dex-flowing-desc\s*\n.*?\n\s*-->', re.DOTALL)

def read_md(path):
    with open(path, "r", encoding="utf-8") as f: return f.read()

def write_md(path, text):
    with open(path, "w", encoding="utf-8") as f: f.write(text)

def set_status(md, name, status):
    icon = STATUS_ICONS.get(status, "\u2b1c")
    icons = ''.join(STATUS_ICONS.values())
    p = re.compile(rf'^(#+\s+)[{icons}]\s+({re.escape(name)})\s*$', re.MULTILINE)
    r, n = p.subn(rf'\1{icon} \2', md)
    return r, n > 0

def add_component(md, parent, name, status="pending"):
    icon = STATUS_ICONS.get(status, "\u2b1c")
    if parent is None:
        h = f"## {icon} {name}\n"
        m = re.search(r'^## ', md, re.MULTILINE)
        return (md[:m.start()] + h + md[m.start():], True) if m else (md.rstrip() + f"\n{h}\n", True)
    icons = ''.join(STATUS_ICONS.values())
    pp = re.compile(rf'^(#+)\s+[{icons}]\s+({re.escape(parent)})\s*$', re.MULTILINE)
    m = pp.search(md)
    if not m: return md, False
    d = len(m.group(1)) + 1; child_pfx = '#' * d; h = f"{child_pfx} {icon} {name}\n"
    rest = md[m.end():]
    nh = re.search(rf'^(#' + '{' + f'1,{d}' + '}' + r'})\s', rest, re.MULTILINE)
    return (md[:m.end()] + h + md[m.end()+nh.start():], True) if nh else (md.rstrip() + f"\n{h}\n", True)

def set_phase(md, phase):
    emoji = {"requirements":"\U0001f4dd","understanding":"\U0001f50d","designing":"\U0001f3d7\ufe0f","planning":"\U0001f4cb",
             "executing":"\U0001f680","verifying":"\u2705","complete":"\U0001f389"}
    qm = "\u2753"
    nl = "*\u72b6\u6001: " + emoji.get(phase, qm) + " " + phase + "*"
    r, n = re.compile(r'^\*\u72b6\u6001:.*$', re.MULTILINE).subn(nl, md)
    return r, n > 0

def set_current(md, name):
    nl = f"*\u5f53\u524d: {name or 'none'}*"
    p = re.compile(r'^\*\u5f53\u524d:.*$', re.MULTILINE)
    if p.search(md): return p.sub(nl, md), True
    m = re.search(r'^(\*\u72b6\u6001:.*)$', md, re.MULTILINE)
    return (md[:m.end()] + '\n' + nl + md[m.end():], True) if m else (md, False)

def upsert_block(md, block_re, tag, content):
    block = f'<!--{tag}\n{content}\n-->'
    if block_re.search(md): return block_re.sub(block, md)
    return md.rstrip() + '\n\n' + block + '\n'

def usage():
    print("""Usage: python update.py <project_dir> <action> [args...]
Actions: status|add|phase|plan|current|descriptions""")
    sys.exit(1)

def main():
    if len(sys.argv) < 3: usage()
    proj_dir, action = sys.argv[1], sys.argv[2]
    md_path = os.path.join(proj_dir, "dex-flowing.md")
    if not os.path.exists(md_path):
        print(f"\u274c dex-flowing.md not found"); sys.exit(1)
    md = read_md(md_path); changed = False

    if action == "status":
        if len(sys.argv) < 5: usage()
        name, st = sys.argv[3], sys.argv[4]
        if st not in STATUS_ICONS: print(f"\u274c Invalid: {st}"); sys.exit(1)
        md, ok = set_status(md, name, st)
        if not ok: print(f"\u274c Node '{name}' not found"); sys.exit(1)
        changed = True; print(f"{STATUS_ICONS[st]} {name} \u2192 {st}")

    elif action == "add":
        if len(sys.argv) < 5: usage()
        parent = sys.argv[3] if sys.argv[3] != "root" else None
        name = sys.argv[4]; st = sys.argv[5] if len(sys.argv) > 5 else "pending"
        md, ok = add_component(md, parent, name, st)
        if not ok: print(f"\u274c Parent not found"); sys.exit(1)
        changed = True; print(STATUS_ICONS.get(st, "⬜") + " Added: " + name)

    elif action == "phase":
        if len(sys.argv) < 4: usage()
        ph = sys.argv[3]
        if ph not in VALID_PHASES: print(f"\u274c Invalid phase: {ph}"); sys.exit(1)
        md, ok = set_phase(md, ph)
        if not ok: print("\u274c Could not update phase"); sys.exit(1)
        changed = True; print(f"\U0001f4cc Phase \u2192 {ph}")

    elif action == "plan":
        if len(sys.argv) < 4: usage()
        plan = json.dumps(json.loads(sys.argv[3]), ensure_ascii=False)
        md = upsert_block(md, PLAN_BLOCK_RE, "dex-flowing-plan", plan)
        changed = True; print(f"\U0001f4cb Plan set")

    elif action == "current":
        if len(sys.argv) < 4: usage()
        md, _ = set_current(md, sys.argv[3])
        changed = True; print(f"\U0001f3af Current \u2192 {sys.argv[3]}")

    elif action == "descriptions":
        if len(sys.argv) < 4: usage()
        desc = json.dumps(json.loads(sys.argv[3]), ensure_ascii=False)
        md = upsert_block(md, DESC_BLOCK_RE, "dex-flowing-desc", desc)
        changed = True; print(f"\U0001f4dd Descriptions updated")

    else:
        print(f"\u274c Unknown action: {action}"); usage()

    if changed: write_md(md_path, md)

if __name__ == "__main__": main()
