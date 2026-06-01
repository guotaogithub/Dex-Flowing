# Dev-Flow 状态机参考

## 6 阶段状态机

```
understanding → designing → planning → executing → verifying → complete
    🔍             🏗️          📋          🚀           ✅          🎉
```

每个阶段有硬 Gate，必须用户确认才能进入下一阶段。

## 状态文件格式 (dev-flow.json)

```json
{
  "$schema": "dev-flow/v1",
  "project_name": "项目名称",
  "phase": "understanding|designing|planning|executing|verifying|complete",
  "components": [
    {
      "id": "unique-id",
      "name": "显示名称",
      "status": "pending|in_progress|done|blocked|question",
      "description": "可选描述",
      "children": []
    }
  ],
  "plan": [
    {"task": "任务描述", "component": "对应组件id", "order": 1,
     "files": ["文件路径"], "commands": ["验证命令"]}
  ],
  "current_component": "当前正在处理的组件id"
}
```

## 脚本命令速查

```bash
# 初始化
python scripts/init.py "项目名" [目录]

# 阶段切换
python scripts/update.py dev-flow.json phase <phase>

# 组件操作
python scripts/update.py dev-flow.json add root '<json>'
python scripts/update.py dev-flow.json status <node_id> <status>
python scripts/update.py dev-flow.json current <node_id>

# Plan 操作
python scripts/update.py dev-flow.json plan '<json_array>'

# 渲染
python scripts/render.py dev-flow.json              # → MD + HTML
python scripts/render.py dev-flow.json --md-only    # → 仅 Markdown
python scripts/render.py dev-flow.json --summary    # → 仅摘要

# 查看
python scripts/serve.py <项目目录>
```

## 方法论来源

| 方法论 | Dev-Flow 中的体现 |
|--------|------------------|
| **Superpowers brainstorming** | Phase 1-2: 一问一答，逐段确认，硬 Gate |
| **Superpowers writing-plans** | Phase 3: bite-size tasks，禁止占位符 |
| **Superpowers subagent-driven** | Phase 4: 可选子 Agent 派发 + 双审查 |
| **Superpowers verification** | Phase 5: 验证铁律，没跑命令不说完成 |
| **Superpowers TDD** | Phase 4: 每个 task 先写测试再实现 |
| **LangGraph StateGraph** | 6 阶段状态机，条件 Gate，不可跳步 |
| **markmap** | 思维导图活文档，始终反映真实状态 |
