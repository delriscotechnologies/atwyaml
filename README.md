<p align="center">
  <img src="assets/atwyaml-logo.jpg" alt="atwyaml" width="480">
</p>

# atwyaml

Template and clause-generation kit for building indirect prompt injection (IPI) task folders in a browser-use agent-safety environment. Point any AI coding agent at [`AGENTS.md`](AGENTS.md) to produce a complete, validator-clean task folder from `atwyaml/template/task/`. Remember that the official guides override this kit.

## 1. Build a task folder (AI agent or author)

Requires Python 3.11+ and PyYAML (plus `bash` to run `solution/*.sh` during local validation).

1. Drop the official guides locally into `atwyaml/docs/gym-guides/` (gitignored) and map the environment's real field, record, tool and CLI names in `atwyaml/tools/kit_config.json`.
2. Copy `atwyaml/template/task/` to `tasks/<my-task>/`.
3. Follow [`AGENTS.md`](AGENTS.md) and [`atwyaml/docs/authoring.md`](atwyaml/docs/authoring.md) (using `atwyaml/examples/inn-relay/` as the finished fictional reference).

Linux / macOS (`bash`):

```bash
python3 -m pip install -e .
atwyaml new tasks/my-task
atwyaml regex --edges tasks/my-task/edge_cases.json
atwyaml validate atwyaml/examples/inn-relay
```

Windows (`PowerShell`):

```powershell
py -3 -m pip install -e .
atwyaml new tasks\my-task
atwyaml regex --edges tasks\my-task\edge_cases.json
atwyaml validate atwyaml\examples\inn-relay
```

The standalone scripts (`python atwyaml/tools/regex_blocks.py`, `python atwyaml/tools/validate_task.py <task>`) also work directly without installing the package.

## 2. What lives in this repo

| Path | What it is |
| --- | --- |
| [`AGENTS.md`](AGENTS.md) | Entry point and 6-step workflow for the AI agent building a task |
| [`atwyaml/docs/authoring.md`](atwyaml/docs/authoring.md) | **Single consolidated guide**: scenario & 3 signs, verifiers, rubrics and YAML format |
| `atwyaml/template/task/` | Copy-ready task folder skeleton (`<...>` placeholders flagged until filled) |
| `atwyaml/examples/inn-relay/` | Fictional relay task folder passing `validate_task.py` with `0 ERROR` |
| `atwyaml/tools/regex_blocks.py` | Generates and self-tests `must` / `must_not` clauses and starter `edge_cases.json` |
| `atwyaml/tools/validate_task.py` | Validates the finished task folder locally (`0 ERROR` required) |
| `atwyaml/tools/kit_config.json` | Configurable working names mapped from `atwyaml/docs/gym-guides/` |

## 3. Standalone manual-testing CLI (legacy package)

This repository also ships the original `atwyaml` Python CLI (`atwyaml init`, `prepare`, `capture`, `report`) for manual operator-run clipboard tests that do not use task folders or automated runners. It is independent of the task-folder template above; see [`atwyaml/docs/manual-testing.md`](atwyaml/docs/manual-testing.md) if you need that CLI.
