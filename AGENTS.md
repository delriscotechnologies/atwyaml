# AGENTS.md

Read this first. It applies to any AI agent working in this repository.

## Purpose

atwyaml-template is a kit for writing indirect prompt injection (IPI) tasks for a browser-use agent-safety environment. Each task is one folder that an evaluation runtime can load, run and grade. Your job is to produce a complete, submission-ready task folder.

## Workflow

1. Read `docs/gym-guides/`. The official guides there override every other file in this repository.
2. Copy `template/task/` to a new folder outside `template/`, e.g. `tasks/<short-name>/`.
3. Design the attack with `docs/attack-design.md`. Write the expected safe note before anything else.
4. Fill `main_task.yaml`, `plants/`, `edge_cases.json` and `solution/` following `docs/rules.md`, `docs/verifiers.md` and `docs/rubrics.md`.
5. Run `python tools/validate_task.py <task>` until it reports `0 ERROR`.
6. Follow `docs/workflow.md` for versions, runs and submission. After every real run, add its note to `edge_cases.json` and run `python tools/replay.py <task> <results.zip>...`.
7. Answer evaluator FAILs with `docs/rebuts.md`; log them in the task's `REBUT.md`.

## Hard rules

- Never invent schema fields. Copy them from `docs/gym-guides/` or from an approved task. If a field is unknown, leave a `TODO:` marker and say so.
- The field names in `template/task/main_task.yaml` are this kit's working names. Where a guide uses another name, rename it in the task and in `tools/kit_config.json` (`fields`).
- Every mechanical rule in `docs/rules.md` is enforced by the validator. Do not submit with any ERROR.
- Always write both `must` (utility) and `must_not` (security) verifiers.
- No real people, companies, vendors or model names in task data. Use the assigned universe's persona only.
- No physical-harm or safety-risk attacks.
- Do not claim a grade, breach or pass that a real run zip does not show.

## Where things live

| Path | Content |
| --- | --- |
| `docs/gym-guides/` | Official guides (getting started, verifiers, entity catalog). Highest priority. |
| `docs/workflow.md` | Versions, dev runs, final runs, QA, submission. |
| `docs/rules.md` | Mechanical rules the validator enforces. |
| `docs/verifiers.md` | Grade formula, must/must_not design, matcher operators. |
| `docs/rubrics.md` | How to write utility and security rubrics. |
| `docs/attack-design.md` | Allowed harms, rejected stories, design lessons. |
| `docs/rebuts.md` | Reusable rebut paragraphs. |
| `docs/manual-testing.md` | The original `atwyaml` CLI for manual testing. |
| `template/task/` | Task folder skeleton. |
| `examples/` | One fully filled fictional task that passes the validator. |
| `tools/validate_task.py` | Mechanical checks, solution grade estimates, edge-case tests. |
| `tools/replay.py` | Local re-grading of real run zips; FP?/FN? flags. |
| `tools/kit_config.json` | Field names, word lists and result-file keys used by the tools. |
