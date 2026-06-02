# Phase: EXECUTE

**Goal**: implement the current task step by step, updating the mind map before and after each step. Each task runs its own EXECUTE cycle independently.

**Entry**: phase = executing. Current task must be set.

## Per-Step Loop

For each step in the current task's plan:

1. **Mark the step's component as in_progress** on the mind map (see commands.md: status, current, render).

2. **TDD implementation**:
   a. Write failing test
   b. Run test → confirm failure
   c. Write minimal implementation
   d. Run test → confirm pass
   e. Commit

3. **Mark the component as done** (see commands.md: status, render).

4. **Next step** — repeat.

## When Blocked

- Code issue → fix it yourself (do not change the plan)
- Plan is wrong → stop, update plan, confirm with user
- Architecture needs change → stop, update map, confirm with user
- Need information → ask the user

Do not force through blockers.

## Completion

All steps done, component ✅ → advance to verifying (see commands.md: phase). Then return to step 2 of Execution Logic for next task.

**Status icons**: 🟡 in_progress | ✅ done | 🚫 blocked
