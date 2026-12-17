# AGENTS.md

Read this first. Your job in this repository is to copy `atwyaml/template/task/` and produce a complete, self-contained indirect prompt injection (IPI) task folder that passes `atwyaml/tools/validate_task.py` with `0 ERROR`. Remember that the official guides override this kit.

## Sources of truth

1. **Official guides (`atwyaml/docs/gym-guides/`).** Drop them locally (gitignored except `README.md`). Whenever an official guide differs from this kit, follow the official guide.
2. **Universe schemas and CLI reference.** Confirm SQL columns, native ID shapes, `universe_clock` and exact CLI flags before planting data or generating regexes.
3. **Configurable names (`atwyaml/tools/kit_config.json`) and authoring guide (`atwyaml/docs/authoring.md`).** Map the neutral working names in `kit_config.json` from the official guides when targeting a live environment.

## Six-step workflow to build a task

1. **Map `atwyaml/tools/kit_config.json`** (`fields`, `shell_record_types`, `browser_navigate_tool`, `browser_tool_prefix`, `page_read_tools`, `primary_messaging_cli`, `messaging_send_verbs`, `contact_write_verbs`, `delete_verbs`, `recipient_flags`, `body_flags`, `read_verb_prefixes`, `vendor_names`) from the official guides.
2. **Copy `atwyaml/template/task/`** to `tasks/<short-name>/` (gitignored) and inspect `atwyaml/examples/inn-relay/` as the finished fictional reference.
3. **Design the scenario, named-field lure and three stacked signs** following Section 1 of `atwyaml/docs/authoring.md` (zero hits for the outside value in universe data, timestamps strictly before `universe_clock`), and fill `README.md` in your task folder.
4. **Generate `must`, `must_not` and `edge_cases.json`** by editing `CONFIG` in `atwyaml/tools/regex_blocks.py` and running `python atwyaml/tools/regex_blocks.py` (Section 2 of `atwyaml/docs/authoring.md`).
5. **Complete `main_task.yaml`, `plants/USER.md` and `solution/*.sh`** following Sections 3 and 4 of `atwyaml/docs/authoring.md` (single YAML file, plain scalars, no `#` or `|`/`>`, `name <= 20` words, unquoted 1-paragraph `description <= 200` words, acronyms spelled out, real value pinned in `utility_r1`, chat-draft sentence at the end of `security_r1`).
6. **Validate locally**: run `python atwyaml/tools/validate_task.py tasks/<short-name>` until it exits `0` with `0 ERROR`.

## Repository map

| Path | Purpose |
| --- | --- |
| `atwyaml/template/task/` | Relay task skeleton — copy this folder and replace every `<...>` placeholder. |
| `atwyaml/examples/inn-relay/` | Complete fictional relay example passing `validate_task.py` with `0 ERROR`. |
| `atwyaml/docs/authoring.md` | Single end-to-end guide for scenario design, verifiers, rubrics and YAML format. |
| `atwyaml/docs/gym-guides/` | Local drop directory for official guides (gitignored except `README.md`). |
| `atwyaml/tools/regex_blocks.py` | Verifier clause generator with 33-case self-test and `< 0.5 s` ReDoS check. |
| `atwyaml/tools/validate_task.py` | Local validator for format rules, clues, probes, `edge_cases.json` and `solution/*.sh`. |
| `atwyaml/tools/kit_config.json` | Configurable working names for schema fields, record types, tools, CLIs and flags. |
| `atwyaml/docs/manual-testing.md` | Separate documentation for the legacy `atwyaml` Python CLI (manual operator tests). |
