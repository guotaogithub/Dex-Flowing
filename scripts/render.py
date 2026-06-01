#!/usr/bin/env python3
"""
Render dev-flow.md (+ dev-flow.json) to dev-flow.html.

PRIMARY source: dev-flow.md (structured markdown with status icons)
AUXILIARY source: dev-flow.json (plan, timestamps, descriptions)
"""
import json, sys, os, re as _re
from datetime import datetime

STATUS_ICONS = {
    "pending": "⬜", "in_progress": "🟡", "done": "✅",
    "blocked": "🚫", "question": "⚠️"
}

def parse_md(md_path):
    """Parse dev-flow.md to state dict."""
    status_map = {"⬜":"pending","🟡":"in_progress","✅":"done","🚫":"blocked","⚠️":"question"}
    with open(md_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    project_name = ""
    phase = "understanding"
    components = []
    stack = []
    for line in lines:
        line = line.rstrip()
        if not line: continue
        if line.startswith("# ") and not line.startswith("## "):
            m = _re.match(r'^# 📦 (.+)', line)
            if m: project_name = m.group(1)
            continue
        if line.startswith("*状态:"):
            m = _re.search(r'([a-z_]+)', line)
            if m: phase = m.group(1)
            continue
        heading = _re.match(r'^(#{2,6})\s+(.*)', line)
        if not heading: continue
        depth = len(heading.group(1))
        content = heading.group(2)
        icon_m = _re.match(r'^([⬜🟡✅🚫⚠️])\s+(.+)', content)
        if not icon_m: continue
        icon, name = icon_m.group(1), icon_m.group(2)
        cid = _re.sub(r'[^a-zA-Z0-9\u4e00-\u9fff_-]', '-', name.lower()).strip('-')
        comp = {"id": cid, "name": name, "status": status_map.get(icon,"pending"), "children": []}
        while stack and stack[-1][0] >= depth:
            stack.pop()
        if depth == 2:
            components.append(comp); stack = [(depth, comp)]
        elif stack:
            stack[-1][1]["children"].append(comp); stack.append((depth, comp))
    return {"project_name": project_name or "Project", "phase": phase,
             "components": components, "plan": [], "current_component": None,
             "updated_at": datetime.now().isoformat()}

def state_to_md(state):
    """Convert state back to markdown."""
    def render_nodes(comps, depth=2):
        lines = []
        for c in comps:
            icon = STATUS_ICONS.get(c.get("status","pending"),"⬜")
            prefix = "#" * min(depth, 6)
            lines.append(f"{prefix} {icon} {c['name']}")
            desc = c.get("description","")
            if desc: lines.append(f"\n{desc}\n")
            lines.extend(render_nodes(c.get("children",[]), depth+1))
        return lines
    lines = [f"# 📦 {state.get('project_name','Project')}", ""]
    phase = state.get("phase","understanding")
    emoji = {"understanding":"🔍","designing":"🏗️","planning":"📋","executing":"🚀","verifying":"✅","complete":"🎉"}
    lines.append(f"*状态: {emoji.get(phase,'❓')} {phase}*")
    lines.append("")
    lines.extend(render_nodes(state.get("components",[])))
    return "\n".join(lines)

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
    lines = [f"项目: {state.get('project_name','N/A')}",
             f"阶段: {state.get('phase','N/A')}",
             f"进度: {done}/{total} 完成 ({pct}%)"]
    for s, icon in STATUS_ICONS.items():
        if s in bs: lines.append(f"  {icon} {s}: {bs[s]}")
    return "\n".join(lines)

def main():
    if len(sys.argv) < 2:
        print("Usage: python render.py <project_dir> [--md-only] [--summary]")
        sys.exit(1)
    arg = sys.argv[1]
    md_only = "--md-only" in sys.argv
    summary_only = "--summary" in sys.argv
    
    if os.path.isdir(arg):
        proj_dir = arg
    elif os.path.isfile(arg):
        proj_dir = os.path.dirname(os.path.abspath(arg))
    else:
        print(f"❌ Invalid path: {arg}"); sys.exit(1)
    
    md_path = os.path.join(proj_dir, "dev-flow.md")
    json_path = os.path.join(proj_dir, "dev-flow.json")
    
    # PRIMARY: parse .md
    if not os.path.exists(md_path):
        print(f"❌ dev-flow.md not found in {proj_dir}"); sys.exit(1)
    
    state = parse_md(md_path)
    
    # Merge .json metadata
    if os.path.exists(json_path):
        with open(json_path, "r", encoding="utf-8") as f:
            meta = json.load(f)
        state["plan"] = meta.get("plan", [])
        state["current_component"] = meta.get("current_component")
        state["created_at"] = meta.get("created_at", "")
        state["phase"] = meta.get("phase", state["phase"])
        descs = meta.get("descriptions", {})
        def merge(comps):
            for c in comps:
                if c["id"] in descs: c["description"] = descs[c["id"]]
                merge(c.get("children",[]))
        merge(state["components"])
    
    # Always sync .md (ensure it reflects current state)
    md_text = state_to_md(state)
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md_text)
    
    if md_only:
        print(md_text); return
    if summary_only:
        print(state_summary(state)); return
    
    # Generate HTML
    html_path = os.path.join(proj_dir, "dev-flow.html")
    summary = state_summary(state)
    phase = state.get("phase", "understanding")
    project_name = state.get("project_name", "Project")
    md_json = json.dumps(md_text, ensure_ascii=False)
    
    html = TEMPLATE.replace("{{PROJECT_NAME}}", project_name)\
        .replace("{{SUMMARY}}", summary)\
        .replace("{{PHASE}}", phase)\
        .replace("{{UPDATED_AT}}", state.get("updated_at",""))\
        .replace("{{MD_JSON}}", md_json)
    
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"✅ {md_path}  (主数据源)")
    print(f"✅ {html_path}  (思维导图)")
    print(state_summary(state))

TEMPLATE = r'''
<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Dev-Flow: {{PROJECT_NAME}}</title>
<style>
:root {
  --bg: #f5f5f7;
  --surface: #ffffff;
  --text: #1d1d1f;
  --text-secondary: #86868b;
  --accent: #0071e3;
  --accent-light: #e8f4fd;
  --border: rgba(0,0,0,0.1);
  --node-bg: #f0f0f5;
  --node-text: #1d1d1f;
  --node-stroke: #c0c0c8;
  --toolbar-bg: rgba(255,255,255,0.9);
}
:root.dark {
  --bg: #1c1c1e;
  --surface: #2c2c2e;
  --text: #e5e5e7;
  --text-secondary: #98989d;
  --accent: #64d2ff;
  --accent-light: rgba(100,210,255,0.12);
  --border: rgba(255,255,255,0.12);
  --node-bg: #3a3a3c;
  --node-text: #e5e5e7;
  --node-stroke: #5a5a5e;
  --toolbar-bg: rgba(28,28,30,0.9);
}
*{margin:0;padding:0;box-sizing:border-box}
body{
  background:var(--bg);
  color:var(--text);
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",system-ui,sans-serif;
  overflow:hidden;height:100vh;
  transition:background 0.3s,color 0.3s;
}
#toolbar{
  position:fixed;top:0;left:0;right:0;z-index:100;
  display:flex;align-items:center;gap:8px;
  padding:8px 16px;
  background:var(--toolbar-bg);
  backdrop-filter:blur(12px);
  -webkit-backdrop-filter:blur(12px);
  border-bottom:1px solid var(--border);
  flex-wrap:wrap;
}
#toolbar .title{font-size:15px;font-weight:600;color:var(--accent);letter-spacing:-0.2px}
#toolbar .badge{
  font-size:11px;padding:2px 10px;border-radius:10px;
  background:var(--accent-light);color:var(--accent);
  font-weight:500;
}
#toolbar .phase-dot{display:inline-block;width:7px;height:7px;border-radius:50%;margin-right:4px}
#toolbar .phase-dot.brainstorm{background:#ff9f0a}
#toolbar .phase-dot.plan{background:var(--accent)}
#toolbar .phase-dot.execute{background:#30d158}
#toolbar .phase-dot.complete{background:#8e8e93}
#toolbar button{
  padding:5px 12px;border:1px solid var(--border);
  border-radius:6px;background:transparent;
  color:var(--text);cursor:pointer;font-size:12px;
  transition:all 0.15s;font-family:inherit;
}
#toolbar button:hover{background:var(--accent-light);border-color:var(--accent)}
#toolbar button.active{background:var(--accent);color:#fff;border-color:var(--accent)}
#toolbar .spacer{flex:1}
#toolbar .hint{font-size:11px;color:var(--text-secondary)}
#mindmap{width:100%;height:calc(100vh - 46px);margin-top:46px}
#summary-panel{
  position:fixed;right:16px;top:62px;
  background:var(--surface);
  border:1px solid var(--border);
  border-radius:12px;padding:16px 20px;
  font-size:13px;line-height:1.8;
  min-width:200px;display:none;z-index:200;
  box-shadow:0 4px 24px rgba(0,0,0,0.08);
}
#summary-panel.show{display:block}
#summary-panel h3{font-size:14px;margin-bottom:10px;color:var(--accent);font-weight:600}
#summary-panel pre{white-space:pre-line;font-family:inherit;margin:0;color:var(--text)}

/* markmap SVG theming */
svg.markmap{background:var(--bg)!important}
.markmap-node > circle{fill:var(--node-bg);stroke:var(--node-stroke)}
.markmap-node > text{fill:var(--node-text)!important;font-size:14px}
.markmap-node.markmap-node-active > circle{fill:var(--accent-light);stroke:var(--accent)}
.markmap-link{stroke:var(--node-stroke)!important}
.markmap-foreign{color:var(--text)!important}
</style>
</head>
<body>
<div id="toolbar">
  <span class="title">🧭 Dev-Flow</span>
  <span class="badge"><span class="phase-dot {{PHASE}}"></span>{{PHASE}}</span>
  <button id="btn-zoomin" title="放大">🔍+</button>
  <button id="btn-zoomout" title="缩小">🔍-</button>
  <button id="btn-reset" title="重置视图">↺ 重置</button>
  <span class="spacer"></span>
  <button id="btn-theme" title="切换亮色/暗色">🌓</button>
  <button id="btn-summary" title="项目统计">📊</button>
  <button id="btn-refresh" title="刷新" onclick="location.reload()">🔄</button>
  <span class="hint">滚轮缩放 · 拖拽平移 · 点击折叠</span>
</div>
<div id="summary-panel">
  <h3>📊 项目状态</h3>
  <pre>{{SUMMARY}}</pre>
</div>
<svg id="mindmap" class="markmap"></svg>

<script src="https://cdn.jsdelivr.net/npm/d3@7"></script>
<script src="https://cdn.jsdelivr.net/npm/markmap-view@0.17"></script>
<script src="https://cdn.jsdelivr.net/npm/markmap-lib@0.17"></script>
<script>
(function() {
  var Transformer = window.markmap.Transformer;
  var Markmap = window.markmap.Markmap;

  // Decode markdown via JSON (handles UTF-8 correctly, unlike atob)
  var mdContent = {{MD_JSON}};

  if (!Transformer || !Markmap) {
    document.body.innerHTML = '<div style="padding:40px;text-align:center;color:#888">⏳ 正在加载 markmap...<br><small>请检查网络连接</small></div>';
    return;
  }

  // Transform markdown to markmap tree
  var transformer = new Transformer();
  var result = transformer.transform(mdContent);
  var root = result.root;

  // Render
  var svg = document.getElementById('mindmap');
  var mm = Markmap.create(svg, {
    autoFit: true,
    colorFreezeLevel: 2,
    duration: 400,
    maxWidth: 280,
    paddingX: 20,
    spacingHorizontal: 90,
    spacingVertical: 12,
    initialExpandLevel: 3
  }, root);

  setTimeout(function() { mm.fit(); }, 600);

  // ── Toolbar controls ──
  document.getElementById('btn-zoomin').onclick = function() { mm.rescale(1.3); };
  document.getElementById('btn-zoomout').onclick = function() { mm.rescale(0.7); };
  document.getElementById('btn-reset').onclick = function() { mm.fit(); };

  // Summary toggle
  document.getElementById('btn-summary').onclick = function() {
    document.getElementById('summary-panel').classList.toggle('show');
  };

  // Theme toggle
  var themeBtn = document.getElementById('btn-theme');
  var html = document.documentElement;
  var saved = localStorage.getItem('devflow-theme');
  if (saved === 'dark') html.classList.add('dark');
  themeBtn.onclick = function() {
    html.classList.toggle('dark');
    var isDark = html.classList.contains('dark');
    localStorage.setItem('devflow-theme', isDark ? 'dark' : 'light');
    // Re-fit after theme change (SVG may need to repaint)
    setTimeout(function() { mm.fit(); }, 300);
  };

  // Keyboard shortcuts
  document.addEventListener('keydown', function(e) {
    if ((e.key === '+' || e.key === '=') && (e.metaKey || e.ctrlKey)) {
      e.preventDefault(); mm.rescale(1.3);
    }
    if (e.key === '-' && (e.metaKey || e.ctrlKey)) {
      e.preventDefault(); mm.rescale(0.7);
    }
    if (e.key === '0' && (e.metaKey || e.ctrlKey)) {
      e.preventDefault(); mm.fit();
    }
  });
})();
</script>
</body>
</html>

'''

if __name__ == "__main__":
    main()
