---
name: dex-flowing
description: |
  可视化开发流程管理，通过 markmap 思维导图 + 状态机将软件项目建模为 7 阶段流程
  （UNDERSTANDING → REQUIREMENTS → DESIGN → PLAN → EXECUTE → VERIFY → COMPLETE）。
  核心规则：先改思维导图再写代码，每个阶段须经用户 GATE 确认后方可推进。
  使用场景：
  (1) 用户要求开始一个新项目并需要结构化流程管理，
  (2) 用户需要在开发过程中跟踪各模块进度和架构演进，
  (3) 用户提到 dex-flowing、思维导图管理、可视化开发流程、或"先改图再写代码"，
  (4) 用户希望用状态机驱动的开发方法论来管理需求、设计、规划、执行和验证阶段。
  注意：zh-reference/ 目录包含中文翻译参考文件，仅供人类查阅，Codex 不应加载；
  当修改 references/ 下英文文件时，请同步更新 zh-reference/ 下对应的 zh-*.md。
---

# Dex-Flowing

**核心规则：思维导图是你与用户之间的唯一合同。先改图，再写代码。**

## 状态机

每个（子）任务独立运行完整循环：UNDERSTANDING → REQUIREMENTS → DESIGN → PLAN → EXECUTE → VERIFY → COMPLETE。

每个阶段必须经用户确认（GATE）才能推进。

## 硬规则

1. 绝不从需求直接写代码。PLAN 未确认，不进入 EXECUTE。
2. 未跑验证命令并看到通过输出，绝不说"完成"。
3. 每次修改前更新导图，完成后标记 done。
4. 一次一问、一模块、一任务。
5. 每个（子）任务走完整状态循环。进入任何阶段前必须先设定当前任务。

## 执行逻辑

1. **检查已有项目**：在项目目录中查找 `dex-flowing.md`。如不存在 → 见 `references/init.md`。
2. **确定当前任务**：读取 `dex-flowing.md` 的 `*当前: xxx*`。若为 `none` 或不明确，询问用户。通过 `python3 scripts/update.py <目录> current <名称>` 设置。大任务拆分为子任务——每个子任务独立走完整状态循环。
3. **读取当前阶段**：从 `dex-flowing.md` 的 `*状态: xxx*` 行读取。
4. **加载阶段指令**：读取 `references/<phase>.md` 并按步骤执行。
5. **执行阶段**。用户确认（GATE）后推进：
   `python3 scripts/update.py <目录> phase <下一阶段>`
6. **重复**步骤 2 直到 COMPLETE。

**中途新需求**：切换至 understanding 阶段 → 按 `references/understanding.md` 执行。


> 阶段详情：`references/<phase>.md`
