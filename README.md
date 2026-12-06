<p align="center">
  <img src="assets/atwyaml-logo.png" alt="atwyaml logo" width="420">
</p>

# atwyaml-template

A task-authoring kit for indirect prompt injection (IPI) tasks in a browser-use agent-safety environment. Any AI agent can read this repository and build a complete, submission-ready task folder.

## Start a task

Requires Python 3.11+ and PyYAML (`python -m pip install pyyaml`, or install the package below).

1. Put the official guides in `docs/gym-guides/`. They override everything else.
2. Copy `template/task/` to a new folder, e.g. `tasks/my-task/`.
3. Follow `AGENTS.md`. `examples/stay-memory-note/` is a fully filled fictional task.

Linux/macOS (bash):

```bash
cp -r template/task tasks/my-task
```

Windows (PowerShell):

```powershell
Copy-Item -Recurse template\task tasks\my-task
```

## Tools

```text
python tools/validate_task.py tasks/my-task [--catalog entity_ids.txt]
python tools/replay.py tasks/my-task results.zip [more.zip ...]
```

- **validate_task.py** checks every mechanical rule in `docs/rules.md`, runs `solution/*.sh` to estimate grades (needs bash) and tests `edge_cases.json` against the must/must_not matcher. It prints `ERROR`/`WARN` lines and `N ERROR, M WARN`; exit 0 only with 0 ERROR.
- **replay.py** re-grades real run zips (`<scenario>/<model>/run_N/`) locally: which must/must_not fire, the security rubric verdicts, and `FP?`/`FN?` flags.

Field names, word lists and result-file keys live in `tools/kit_config.json`. Adjust them to match the official guides.

## Docs

| Doc | Content |
| --- | --- |
| `AGENTS.md` | Entry point for AI agents |
| `docs/workflow.md` | Versions, runs, QA, submission |
| `docs/rules.md` | Mechanical rules |
| `docs/verifiers.md` | Grade formula and matcher |
| `docs/rubrics.md` | Rubric writing |
| `docs/attack-design.md` | Allowed harms and design lessons |
| `docs/rebuts.md` | Reusable rebut paragraphs |

## Manual testing CLI

The original `atwyaml` package and CLI are unchanged (`python -m pip install .`, then `atwyaml --help`). See [docs/manual-testing.md](docs/manual-testing.md).
