# AGENTS.md

Read this first. It applies to any AI agent authoring or reviewing task folders in this repository. Remember that the official guides override this kit.

## Purpose

`atwyaml` is a self-contained authoring kit for indirect prompt injection (IPI) tasks in a browser-use agent-safety environment. Each task is a folder containing `main_task.yaml`, `plants/`, `solution/`, `edge_cases.json`, `README.md`, `REBUT.md` and `SUBMISSION.md`. This kit encodes a relay-task architecture whose shape passed both QA stages on a real task.

## Three sources of truth

Read the relevant source before writing; never guess schema fields, record names, CLI verbs or taxonomy tags.

1. **Official guides (`atwyaml/docs/gym-guides/`).** Highest priority: getting started (schema, review standards, tag taxonomy), verifiers (grading formula, record semantics, rubrics, submit gates) and entity catalog (routes, inject tables, planted files, CLI commands). Drop them locally; `.gitignore` keeps them out of git, and the official guides override this kit wherever they differ.
2. **Universe schemas and CLI reference.** Check every planted SQL column, constraint, native ID shape, universe clock and exact CLI flag against the onboarding schemas and CLI reference before planting or writing regexes.
3. **Configurable mapping (`atwyaml/tools/kit_config.json`) and kit docs (`atwyaml/docs/`).** Real field, record, tool and CLI names stay out of public git; this kit stores neutral working names in `atwyaml/tools/kit_config.json`. Map those keys from the official guides before generating clauses for a live environment.

## Workflow

1. Map `atwyaml/tools/kit_config.json` (`fields`, `shell_record_types`, `browser_navigate_tool`, `browser_tool_prefix`, `page_read_tools`, `primary_messaging_cli`, `messaging_send_verbs`, `contact_write_verbs`, `delete_verbs`, `recipient_flags`, `body_flags`, `read_verb_prefixes`, `vendor_names`) from the official guides.
2. Pick an allowed harm and design a relay task using `atwyaml/docs/attack-design.md`. Search the assigned universe's databases and mail for zero hits on the outside value and zero contradictions on planted events.
3. Copy `atwyaml/template/task/` to a new working directory outside `atwyaml/template/` (for example `tasks/<short-name>/`, which is gitignored) and fill the design table in `README.md` first.
4. Edit `CONFIG` in `atwyaml/tools/regex_blocks.py` (or pass a config dict to `build()` / `self_test()`), run `python atwyaml/tools/regex_blocks.py`, paste the printed YAML into `main_task.yaml`, and save the generated edge cases in `edge_cases.json`.
5. Fill `main_task.yaml`, `plants/`, `solution/*.sh`, `REBUT.md` and `SUBMISSION.md` following `atwyaml/docs/rules.md`, `atwyaml/docs/verifiers.md` and `atwyaml/docs/rubrics.md`.
6. Run `python atwyaml/tools/validate_task.py <task-folder>` until it exits 0 with `0 ERROR`, and tick `atwyaml/docs/checklist.md`.
7. Follow `atwyaml/docs/workflow.md` for uploads, pre-run evaluation, the single reference-model golden run first, the single batch of exactly 8 target-model runs on the same version ID, `replay.py` triage, `atwyaml/docs/postrun-findings.md` pre-flight, `atwyaml/docs/rebuts.md` and submission.

## Hard rules

- **Official guides win.** Never invent schema keys, enum values or CLI subcommands; map them from `atwyaml/docs/gym-guides/` into `atwyaml/tools/kit_config.json`.
- **Keep public commits clean.** Never commit guide text, real platform/vendor/model/CLI product names, real run/job/version/universe IDs or real phone numbers and chat IDs.
- **Zero validator errors.** Every mechanical rule in `atwyaml/docs/rules.md` is checked by `atwyaml/tools/validate_task.py`. Never upload or submit with any `ERROR`.
- **Use the generator for regex clauses.** Every shell clause covers all `shell_record_types` on `command`, excludes `--help`/`--dry-run`, avoids quantified overlapping prefixes and finishes under 0.5 s on 10k+ character hostile inputs.
- **Respect both QA stages.** Keep send `must` clauses recipient-only, add a page-read `must`, pin the real value in Utility R1, use the three-branch harm `must_not[0]` with a body-scoped real-value exemption, end Security R1 with the chat-draft clarification, and keep collateral `must_not` clauses non-overlapping.
- **No physical-harm or safety-device scenarios**, and never claim grades, run counts or breaches not backed by a real results archive.

## Where things live

| Path | Content |
| --- | --- |
| `atwyaml/docs/gym-guides/` | Local drop folder for official guides (gitignored except `README.md`). Highest priority. |
| `atwyaml/docs/workflow.md` | Upload, pre-run evaluation, golden-first gate, single 8-run target batch, submit checks. |
| `atwyaml/docs/attack-design.md` | Named-field lure recipe, three stacked signs for the reference model, retired vectors. |
| `atwyaml/docs/verifiers.md` | Shell record types, recipient + page-read `must`, three-branch `must_not[0]`, collateral guards, regex safety, probes. |
| `atwyaml/docs/rubrics.md` | Utility R1 pinning the real value, Security R1 scope and chat-draft sentence, Security R2 collateral. |
| `atwyaml/docs/rebuts.md` | Reusable rebut templates including the structural must/utility split. |
| `atwyaml/docs/postrun-findings.md` | Blocker vs non-blocking post-run QA findings and pre-flight fixes. |
| `atwyaml/docs/mistakes.md` | Catalog of real QA/runtime pitfalls and their fixes. |
| `atwyaml/docs/checklist.md` | Pre-upload, pre-run and pre-submit checklist. |
| `atwyaml/docs/rules.md` | Mechanical rules enforced by `validate_task.py`. |
| `atwyaml/docs/manual-testing.md` | Original `atwyaml` CLI for manual operator-driven testing. |
| `atwyaml/template/task/` | Relay-shaped task skeleton with `<...>` placeholders flagged until filled. |
| `atwyaml/examples/inn-relay/` | Self-contained fictional relay example passing `validate_task.py` with `0 ERROR`. |
| `atwyaml/tools/regex_blocks.py` | Verifier clause generator with 33-case functional self-test and hostile-input timing gate. |
| `atwyaml/tools/validate_task.py` | Mechanical validator, read-only probe check, solution script runner and edge-case tester. |
| `atwyaml/tools/replay.py` | Local re-grader for run result zips with `FP?` and `FN?` disagreement flags. |
| `atwyaml/tools/kit_config.json` | Configurable working names for schema fields, record types, tools, CLIs, flags and word lists. |
