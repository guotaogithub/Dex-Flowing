# 阶段：REQUIREMENTS（需求）

**目标**：将所有功能/需求列为思维导图节点。每个需求是一个任务，将走完整状态循环。大需求应拆分为子任务。

**进入条件**：phase = requirements。当前任务必须已设定。

## 步骤

1. **列出需求**：询问用户期望的功能（新项目）或识别剩余缺口（存量项目）。每个需求添加为一级节点（见 commands.md: add root）。

2. **拆分大需求**：如果某个需求跨多个模块或超过 30 分钟工作量，拆分为子任务。子任务作为子节点添加。每个子任务独立走完整状态循环。

3. **标记已实现功能**：存量项目中，识别已实现的功能并以 `done` 状态添加（见 commands.md: add root with status）。

4. **标记待讨论**：任何需讨论的功能标记为 `question`（见 commands.md: status）。

5. **渲染并审查** 思维导图（见 commands.md: render, serve）。

6. **逐一确认每个需求**。状态含义：
   - ✅ done = 已实现
   - ⬜ pending = 已规划，未开始
   - ⚠️ question = 待讨论

7. **GATE** — 所有需求已确认，推进至 designing（见 commands.md: phase）。

**状态图标**：⬜ pending | ✅ done | ⚠️ question
