# Phase: UNDERSTANDING

**Goal**: understand what the user wants to build, why, and what success looks like.

**Entry**: two paths —
- **New project**: `dex-flowing.md` exists with phase = understanding (created by init).
- **Mid-project new requirement**: any phase, user raises a new requirement or change request. Switch phase to understanding first: `python3 scripts/update.py <dir> phase understanding`, then continue below. Preserve existing map nodes — new requirements become additional top-level nodes.

## Steps

1. **Explore context** — mid-project: read `dex-flowing.md` to understand current architecture, already-implemented modules (✅ done nodes), and pending work. New project: confirm tech stack and runtime environment.

2. **Ask questions one at a time** — one question per turn, do not flood. Prefer multiple-choice over open-ended. Cover: target users, core features, constraints, success criteria.

3. **Assess scope** — if the request spans multiple independent subsystems, call it out and suggest splitting into sub-projects.

4. **Task prioritization** (mid-project only) — after adding new requirements to the map, check for multiple incomplete tasks:
   - Count ⬜ pending and 🟡 in_progress nodes.
   - If more than one incomplete task exists, ask the user: "Here are the current incomplete tasks: [list each with status]. What order should I work on them?"
   - Do not advance past GATE until the user confirms the execution order.

5. **GATE** — once requirements are clear and (if applicable) task order is confirmed, advance to requirements (see commands.md: phase).

**Status icons**: ⬜ pending | ⚠️ question

**Hard rule**: Do not generate architecture diagrams before entering DESIGN.

**Data format**: `dex-flowing.md` uses markdown headings for the component tree. Metadata (plan, descriptions) is stored as HTML comments at end of file.
