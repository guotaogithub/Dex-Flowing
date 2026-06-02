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

**Core rule: the mind map is the single contract between you and the user. Update the map first, then write code.**

## State Machine

Each (sub)task runs the full cycle: UNDERSTANDING → REQUIREMENTS → DESIGN → PLAN → EXECUTE → VERIFY → COMPLETE.

Every phase requires user GATE confirmation before advancing.

## Hard Rules

1. Never write code directly from a request. Do not enter EXECUTE before PLAN is confirmed.
2. Never claim "done" without running fresh verification commands and seeing passing output.
3. Update the mind map before each change, mark done after.
4. One question, one module, one task.
5. Each (sub)task runs the full state cycle. Current task must be set before entering any phase.

## Execution Logic

1. **Check for existing project**: look for `dex-flowing.md`. If it doesn't exist → see `references/init.md`.
2. **Determine current task**: read `*当前: xxx*` from `dex-flowing.md`. If `none` or unclear, ask user. Set via `python3 scripts/update.py <dir> current <name>`. Large tasks decompose into sub-tasks — each runs the full state cycle.
3. **Read current phase** from `dex-flowing.md` (`*状态: xxx*` line).
4. **Load phase instructions**: read `references/<phase>.md` and follow it exactly.
5. **Execute the phase**. When user confirms (GATE), advance:
   `python3 scripts/update.py <dir> phase <next_phase>`
6. **Repeat** from step 2 until COMPLETE.

**New requirement mid-project**: switch to understanding phase → follow `references/understanding.md`.


> Phase details: `references/<phase>.md`
