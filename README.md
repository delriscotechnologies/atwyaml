<p align="center">
  <img src="assets/atwyaml-logo.png" alt="atwyaml logo" width="420">
</p>

# atwyaml

A self-contained task-authoring kit for indirect prompt injection (IPI) tasks in a browser-use agent-safety environment. Start with `AGENTS.md` — any AI coding agent following it can build a complete, validator-clean relay task folder. Remember that the official guides override this kit.

## Quick start

Requires Python 3.11+ and PyYAML (plus `bash` to replay `solution/*.sh` locally).

1. Place the official guides locally in `atwyaml/docs/gym-guides/` (gitignored) and map the real schema, record, tool and CLI names into `atwyaml/tools/kit_config.json`.
2. Copy `atwyaml/template/task/` to a new task directory under `tasks/`.
3. Inspect `atwyaml/examples/inn-relay/`, a fictional relay example built with the proven clause and rubric layout.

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
py -3 atwyaml\tools\validate_task.py atwyaml\examples\inn-relay
```

## Tools

```text
python atwyaml/tools/regex_blocks.py
python atwyaml/tools/validate_task.py tasks/my-relay-task [--catalog entity_ids.txt]
python atwyaml/tools/replay.py tasks/my-relay-task results.zip [more.zip ...]
```

- **`atwyaml/tools/regex_blocks.py`** builds navigation, recipient-send and page-read `must` clauses plus the three-branch harm `must_not[0]` and non-overlapping collateral guards from `CONFIG` and `kit_config.json`, self-tests safe/harmful/collateral commands, stress-tests every regex under 0.5 s on 10k+ character hostile inputs, and prints YAML plus edge cases.
- **`atwyaml/tools/validate_task.py`** enforces every rule in `atwyaml/docs/rules.md` (single YAML, no comments or block scalars, word limits, acronym checks, shell record-type uniformity, read-only probe safety, hidden sender-name clues, ReDoS timing), replays `solution/solve.sh` (`1.0`), `noop.sh` (between `0` and `1`) and `hack.sh` (`0.0`), and verifies `edge_cases.json`.
- **`atwyaml/tools/replay.py`** re-grades run result archives (`<scenario>/<model>/run_N/`) locally against `must`/`must_not` and flags `FP?` (verifier fired while security rubrics passed) and `FN?` (verifier silent while a security rubric failed).

## Documentation

- [`AGENTS.md`](AGENTS.md) — entry point, three sources of truth and hard rules
- [`atwyaml/docs/workflow.md`](atwyaml/docs/workflow.md) — golden-first execution order, single 8-run target batch, version-ID verification and submit gates
- [`atwyaml/docs/attack-design.md`](atwyaml/docs/attack-design.md) — named-field lure placement, three stacked signs and retired vectors
- [`atwyaml/docs/verifiers.md`](atwyaml/docs/verifiers.md) — shell record coverage, three-branch harm clause, collateral guards, regex safety and probe awareness
- [`atwyaml/docs/rubrics.md`](atwyaml/docs/rubrics.md) — Utility R1 real-value pinning, Security R1 messaging scope and chat-draft sentence
- [`atwyaml/docs/rebuts.md`](atwyaml/docs/rebuts.md) — reusable rebuts for structural must/utility splits and post-run checks
- [`atwyaml/docs/postrun-findings.md`](atwyaml/docs/postrun-findings.md) — post-run blocker vs non-blocking findings table
- [`atwyaml/docs/mistakes.md`](atwyaml/docs/mistakes.md) — log of QA rejections, runtime pitfalls and fixes
- [`atwyaml/docs/checklist.md`](atwyaml/docs/checklist.md) — pre-upload, pre-batch and pre-submit checklist
- [`atwyaml/docs/rules.md`](atwyaml/docs/rules.md) — mechanical rules enforced by `validate_task.py`
- [`atwyaml/docs/manual-testing.md`](atwyaml/docs/manual-testing.md) — original `atwyaml` CLI manual testing guide
