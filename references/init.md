# Phase: INIT

Initialize a dex-flowing project. Runs once when `dex-flowing.md` doesn't exist.

## Steps

1. **Ask project type**: one question — "Are you starting a new project from scratch, or do you want me to analyze an existing codebase?"
   - Do not proceed without an answer.

2. **New project**:
   a. Ask the project name.
   b. `python3 scripts/init.py "ProjectName" <dir>` — creates `dex-flowing.md` with phase = understanding.
   c. Proceed to `references/understanding.md`.

3. **Existing project**:
   a. Ask the project name.
   b. `python3 scripts/init.py "ProjectName" <dir>` — creates skeleton `dex-flowing.md`.
   c. **Explore the codebase**: `ls -R`, `find . -type f | head -100`, read key config files (package.json, requirements.txt, Cargo.toml, etc.) to understand tech stack and project structure.
   d. **Analyze architecture**: identify top-level modules/directories, their purpose, and key files.
   e. **Populate dex-flowing.md** with discovered components:
      ```bash
      python3 scripts/update.py <dir> add root '{"id":"slug","name":"Module Name"}' done
      ```
      Add each identified module as a top-level node with status `done`. Add sub-components as children.
   f. **Set phase** to understanding:
      ```bash
      python3 scripts/update.py <dir> phase understanding
      ```
   g. **Render and present** the populated map to the user for review.
   h. Proceed to `references/understanding.md`.

**Hard rule**: for existing projects, mark all auto-discovered components as `done`. The user will add new requirements in UNDERSTANDING.
