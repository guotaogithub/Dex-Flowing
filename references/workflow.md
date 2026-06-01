# Dev-Flow 工作流参考

## 状态文件格式 (dev-flow.json)

```json
{
  "$schema": "dev-flow/v1",
  "project_name": "项目名称",
  "phase": "brainstorm|plan|execute|complete",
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
    {"task": "任务描述", "component": "对应组件id", "order": 1}
  ],
  "current_component": "当前正在处理的组件id"
}
```

## 脚本命令速查

```bash
# 初始化项目
python scripts/init.py "项目名" [目录]

# 更新状态
python scripts/update.py dev-flow.json status <node_id> <status>
python scripts/update.py dev-flow.json add root '<json>'
python scripts/update.py dev-flow.json phase <phase>
python scripts/update.py dev-flow.json current <node_id>

# 渲染
python scripts/render.py dev-flow.json              # 生成 HTML
python scripts/render.py dev-flow.json --mermaid-only  # 仅输出Mermaid
python scripts/render.py dev-flow.json --summary       # 仅输出摘要

# 启动查看器
python scripts/serve.py <项目目录>
```

## Mermaid 节点规范

- 根节点用 `root((📦 项目名))`
- 状态图标: ⬜ 🟡 ✅ 🚫 ⚠️
- 名称中的 `(` `)` `"` 需转义
