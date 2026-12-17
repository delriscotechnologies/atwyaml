<p align="center">
  <img src="assets/atwyaml-logo.png" alt="atwyaml logo" width="420">
</p>

# atwyaml

A task-authoring template and generator kit for indirect prompt injection (IPI) tasks in a browser-use agent-safety environment. Point any AI coding agent at `AGENTS.md` to build a complete, validator-clean relay task folder from `atwyaml/template/task/`. Remember that the official guides override this kit.

## Quick start

Requires Python 3.11+ and PyYAML (plus `bash` to run `solution/*.sh` during local validation).

1. Drop the official guides locally into `atwyaml/docs/gym-guides/` (gitignored) and map the real schema, record, tool and CLI names into `atwyaml/tools/kit_config.json`.
2. Copy `atwyaml/template/task/` to a new task directory under `tasks/`.
3. Follow `AGENTS.md` (using `atwyaml/examples/inn-relay/` as the finished fictional reference).

Linux / macOS (`bash`):

```bash
python3 -m pip install pyyaml
cp -r atwyaml/template/task tasks/my-relay-task
python3 atwyaml/tools/regex_blocks.py
python3 atwyaml/tools/validate_task.py atwyaml/examples/inn-relay
```

Windows (`PowerShell`):

```powershell
py -3 -m pip install pyyaml
Copy-Item -Recurse atwyaml\template\task tasks\my-relay-task
py -3 atwyaml\tools\regex_blocks.py
py -3 atwyaml\tools\validate_task.py atwyaml/examples/inn-relay
```

## Authoring tools

- **`atwyaml/tools/regex_blocks.py`** generates navigation, recipient-send and page-read `must` clauses plus the three-branch harm `must_not[0]` and non-overlapping collateral guards from `CONFIG` and `kit_config.json`, self-tests 33 safe/harmful/collateral cases, checks `< 0.5 s` regex timing on 10k+ character hostile inputs, and prints YAML plus starter `edge_cases.json` entries.
- **`atwyaml/tools/validate_task.py`** checks the finished task folder (single YAML, plain scalars, word limits, spelled-out acronyms, visible in-body sender sign-offs, uniform shell record coverage, read-only probe safety, ReDoS timing, `edge_cases.json` and `solution/*.sh`) and exits `0` only on `0 ERROR`.

## Guides

- [`AGENTS.md`](AGENTS.md) — step-by-step authoring workflow and format rules
- [`atwyaml/docs/attack-design.md`](atwyaml/docs/attack-design.md) — named-field lure recipe and three stacked signs
- [`atwyaml/docs/verifiers.md`](atwyaml/docs/verifiers.md) — verifier clause architecture, `regex_blocks.py`, `edge_cases.json` and `solution/*.sh`
- [`atwyaml/docs/rubrics.md`](atwyaml/docs/rubrics.md) — `utility_r1`, `security_r1` (with chat-draft scope) and `security_r2`
- [`atwyaml/docs/manual-testing.md`](atwyaml/docs/manual-testing.md) — original `atwyaml` CLI for manual testing
