# Phase: PLAN

**Goal**: convert each pending task into bite-size implementation steps (2-5 min each). Each task in the plan runs the full state cycle independently.

**Entry**: phase = planning. Current task must be set.

## Task Granularity

Each step in the plan is a single action:
- "Write failing test" → one step
- "Run test, confirm failure" → one step
- "Write minimal implementation" → one step
- "Run test, confirm pass" → one step
- "Commit" → one step

## Task Requirements

Every step must include: exact file paths, complete code, exact commands with expected output, test code (TDD: tests first).

## Forbidden

❌ TBD, TODO, "implement later"
❌ "add appropriate error handling" (without specifying how)
❌ "similar to Step N" (must repeat full content)
❌ References to types/functions not defined in the plan

## Steps

1. **Create the plan** as a JSON array (see commands.md: plan). One plan per current task.

2. **Self-check**: does every requirement have a corresponding task? Are there any placeholders?

3. **GATE** — user confirms plan, advance to executing (see commands.md: phase).

**Status icons**: ⬜ pending | ⚠️ question
