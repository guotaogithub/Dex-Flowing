#!/usr/bin/env python3
"""
Render dex-flowing.md to dex-flowing.html.
Sole source: dex-flowing.md — plan/desc stored as HTML comments,
stripped before markmap to prevent garbled output.
"""
import json, sys, os, re as _re
from datetime import datetime

STATUS_ICONS = {
    "pending": "\u2b1c", "in_progress": "\U0001f7e1", "done": "\u2705",
    "blocked": "\U0001f6ab", "question": "\u26a0\ufe0f"
}

_scripts_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)))
if _scripts_dir not in sys.path:
    sys.path.insert(0, _scripts_dir)
from parse_md import parse_markdown

META_RE = _re.compile(r'<!--\s*dex-flowing-(?:plan|desc)\s*\n.*?\n\s*-->', _re.DOTALL)

def parse_md(md_path):
    with open(md_path, "r", encoding="utf-8") as f:
        md_text = f.read()
    result = parse_markdown(md_text)
    return {
        "project_name": result.get("project_name") or "Project",
        "phase": result.get("phase") or "understanding",
        "components": result.get("components", []),
        "plan": result.get("plan", []),
        "current_component": result.get("current_component"),
        "descriptions": result.get("descriptions", {}),
        "updated_at": datetime.now().isoformat()
    }

def state_to_md(state):
    def render_nodes(comps, depth=2):
        lines = []
        for c in comps:
            icon = STATUS_ICONS.get(c.get("status","pending"),"\u2b1c")
            prefix = "#" * min(depth, 6)
            lines.append(f"{prefix} {icon} {c['name']}")
            lines.extend(render_nodes(c.get("children",[]), depth+1))
        return lines
    lines = [f"# \U0001f4e6 {state.get('project_name','Project')}", ""]
    phase = state.get("phase","understanding")
    emoji = {"requirements":"\U0001f4dd","understanding":"\U0001f50d","designing":"\U0001f3d7\ufe0f","planning":"\U0001f4cb","executing":"\U0001f680","verifying":"\u2705","complete":"\U0001f389"}
    phase_icon = emoji.get(phase, "?")
    lines.append("*状态: " + phase_icon + " " + phase + "*")
    current = state.get("current_component")
    lines.append(f"*\u5f53\u524d: {current or 'none'}*")
    lines.append("")
    lines.extend(render_nodes(state.get("components",[])))
    md = "\n".join(lines)
    plan = state.get("plan", [])
    if plan:
        md += "\n\n<!--dex-flowing-plan\n" + json.dumps(plan, ensure_ascii=False) + "\n-->\n"
    desc = state.get("descriptions", {})
    if desc:
        md += "\n<!--dex-flowing-desc\n" + json.dumps(desc, ensure_ascii=False) + "\n-->\n"
    return md

def state_summary(state):
    def count(comps):
        total, bs = 0, {}
        for c in comps:
            total += 1
            s = c.get("status","pending"); bs[s] = bs.get(s,0) + 1
            if c.get("children"):
                ct, cb = count(c["children"]); total += ct
                for k,v in cb.items(): bs[k] = bs.get(k,0) + v
        return total, bs
    total, bs = count(state.get("components",[]))
    done = bs.get("done",0)
    pct = round(done/total*100) if total > 0 else 0
    lines = [f"\u9879\u76ee: {state.get('project_name','N/A')}",
             f"\u9636\u6bb5: {state.get('phase','N/A')}",
             f"\u8fdb\u5ea6: {done}/{total} \u5b8c\u6210 ({pct}%)"]
    for s, icon in STATUS_ICONS.items():
        if s in bs: lines.append(f"  {icon} {s}: {bs[s]}")
    return "\n".join(lines)

def load_template():
    """Load the HTML template from assets/viewer.html."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    tpl_path = os.path.join(script_dir, '..', 'assets', 'viewer.html')
    with open(tpl_path, 'r', encoding='utf-8') as f:
        return f.read()

TEMPLATE = load_template()

def main():
    if len(sys.argv) < 2:
        print("Usage: python render.py <project_dir> [--md-only] [--summary]")
        sys.exit(1)
    arg = sys.argv[1]
    md_only = "--md-only" in sys.argv
    summary_only = "--summary" in sys.argv
    if os.path.isdir(arg): proj_dir = arg
    elif os.path.isfile(arg): proj_dir = os.path.dirname(os.path.abspath(arg))
    else: print(f"\u274c Invalid path: {arg}"); sys.exit(1)
    md_path = os.path.join(proj_dir, "dex-flowing.md")
    if not os.path.exists(md_path): print(f"\u274c dex-flowing.md not found"); sys.exit(1)
    state = parse_md(md_path)
    md_text = state_to_md(state)
    with open(md_path, "w", encoding="utf-8") as f: f.write(md_text)
    if md_only: print(md_text); return
    if summary_only: print(state_summary(state)); return
    clean_md = META_RE.sub('', md_text)
    html_path = os.path.join(proj_dir, "dex-flowing.html")
    summary = state_summary(state)
    phase = state.get("phase", "understanding")
    project_name = state.get("project_name", "Project")
    md_json = json.dumps(clean_md, ensure_ascii=False)
    html = TEMPLATE.replace("{{PROJECT_NAME}}", project_name)\
        .replace("{{SUMMARY}}", summary)\
        .replace("{{PHASE}}", phase)\
        .replace("{{UPDATED_AT}}", state.get("updated_at",""))\
        .replace("{{MD_JSON}}", md_json)
    with open(html_path, "w", encoding="utf-8") as f: f.write(html)
    print(f"\u2705 {md_path}  (\u4e3b\u6570\u636e\u6e90)")
    print(f"\u2705 {html_path}  (\u601d\u7ef4\u5bfc\u56fe)")
    print(state_summary(state))


if __name__ == "__main__":
    main()


if __name__ == "__main__":
    main()
