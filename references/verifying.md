# Phase: VERIFY

**Goal**: confirm all tests pass and the mind map matches the code.

**Entry**: phase = verifying.

## Steps

1. **Run all tests**: `pytest -v` (or the project's test command). All must pass.

2. **Cross-check map vs code** — every ✅ node on the map should have a corresponding code module.

3. **Show final map** (see commands.md: render, serve).

4. **GATE** — all tests pass, map matches code → advance to complete (see commands.md: phase).

5. **If verification fails** — return to executing (see commands.md: phase).

**Status icons**: ✅ done | 🚫 blocked
