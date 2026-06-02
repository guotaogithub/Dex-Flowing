# 阶段：EXECUTE（执行）

**目标**：逐步实现当前任务，每步前后更新思维导图。每个任务独立运行自己的 EXECUTE 循环。

**进入条件**：phase = executing。当前任务必须已设定。

## 每步循环

对当前任务计划中的每步：

1. **将该步骤对应组件标记为 in_progress**（见 commands.md: status, current, render）。

2. **TDD 实现**：
   a. 编写失败的测试
   b. 运行测试 → 确认失败
   c. 编写最小实现
   d. 运行测试 → 确认通过
   e. 提交

3. **标记组件为 done**（见 commands.md: status, render）。

4. **下一步** — 重复。

## 遇到阻塞时

- 代码问题 → 自行修复（不修改计划）
- 计划有误 → 停止，更新计划，与用户确认
- 架构需变更 → 停止，更新导图，与用户确认
- 需要信息 → 询问用户

不要强行越过阻塞。

## 完成

所有步骤完成，组件 ✅ → 推进至 verifying（见 commands.md: phase）。然后回到执行逻辑步骤 2 处理下一个任务。

**状态图标**：🟡 in_progress | ✅ done | 🚫 blocked
