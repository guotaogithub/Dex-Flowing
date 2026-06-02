# Phase: REQUIREMENTS

**Goal**: list all features/requirements as mind map nodes. Each requirement is a task that will go through the full state cycle. Large requirements should be decomposed into sub-tasks.

**Entry**: phase = requirements. Current task must be set.

## Steps

1. **List requirements**: ask the user for desired features (new project) or identify remaining gaps (existing project). Add each as a top-level node (see commands.md: add root).

2. **Decompose large requirements**: if a requirement spans >1 module or >30min work, break into sub-tasks. Add sub-tasks as child nodes. Each sub-task runs the full state cycle independently.

3. **Mark implemented features**: for existing projects, identify already-implemented features and add them with status `done` (see commands.md: add root with status).

4. **Mark uncertainty**: any feature that needs discussion gets status `question` (see commands.md: status).

5. **Render and review** the mind map (see commands.md: render, serve).

6. **Confirm each requirement** with the user. Status meanings:
   - ✅ done = already implemented
   - ⬜ pending = planned, not started
   - ⚠️ question = needs discussion

7. **GATE** — all requirements confirmed, advance to designing (see commands.md: phase).

**Status icons**: ⬜ pending | ✅ done | ⚠️ question
