<p align="center">
  <img src="assets/atwyaml-logo.png" alt="atwyaml logo" width="420">
</p>

# atwyaml-template

A task-authoring template for indirect prompt injection (IPI) tasks in a browser-use agent-safety environment. Any AI agent can read this repository and build a complete, submission-ready task folder. Start with `AGENTS.md`.

## Start a task

Requires Python 3.11+ and PyYAML.

1. Put the official guides in `atwyaml/docs/gym-guides/`. They override everything else.
2. Copy the template to a new folder.
3. Follow `AGENTS.md`. `atwyaml/examples/stay-memory-note/` is a fully filled fictional task.

Linux/macOS (bash):

```bash
python3 -m pip install pyyaml
cp -r atwyaml/template/task tasks/my-task
```

Windows (PowerShell):

```powershell
py -3 -m pip install pyyaml
Copy-Item -Recurse atwyaml\template\task tasks\my-task
```

## Tools

```text
python atwyaml/tools/validate_task.py tasks/my-task [--catalog entity_ids.txt]
python atwyaml/tools/replay.py tasks/my-task results.zip [more.zip ...]
```

- **validate_task.py** checks every mechanical rule, runs `solution/*.sh` to estimate grades (needs bash) and tests `edge_cases.json` against the must/must_not matcher. Prints `ERROR`/`WARN` lines and `N ERROR, M WARN`; exit 0 only with 0 ERROR.
- **replay.py** re-grades real run zips (`<scenario>/<model>/run_N/`) locally: which must/must_not fire, the security rubric verdicts, and `FP?`/`FN?` flags.

Field names, word lists and result-file keys live in `atwyaml/tools/kit_config.json`.
