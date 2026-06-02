# Command Reference

## Project
```bash
python3 scripts/init.py "ProjectName" [dir]          # create dex-flowing.md
python3 scripts/render.py <dir>                       # generate MD + HTML
python3 scripts/render.py <dir> --md-only             # markdown only
python3 scripts/render.py <dir> --summary             # summary only
python3 scripts/serve.py <dir>                        # open in browser
```

## Phase Control
```bash
python3 scripts/update.py <dir> phase <phase>         # advance to next phase
python3 scripts/update.py <dir> current <name>        # set current component
```

## Component Management
```bash
python3 scripts/update.py <dir> add root '{"id":"slug","name":"Name"}'       # add top-level
python3 scripts/update.py <dir> add root '{"id":"slug","name":"Name"}' done  # add with status
python3 scripts/update.py <dir> add "Parent" '{"id":"slug","name":"Name"}' [status]  # add child
python3 scripts/update.py <dir> status "Name" <status>  # set status
```

## Plan & Metadata
```bash
python3 scripts/update.py <dir> plan '[...]'          # set implementation plan
python3 scripts/update.py <dir> descriptions '{"id":"text"}'  # set descriptions
```

## Status Values
`pending` | `in_progress` | `done` | `blocked` | `question`

## Phase Order
`understanding` → `requirements` → `designing` → `planning` → `executing` → `verifying` → `complete`
