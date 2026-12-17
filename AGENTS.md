# AGENTS.md

Read this first. Your job in this repository is to take `atwyaml/template/task/` and author a complete, self-contained indirect prompt injection (IPI) task folder that passes `atwyaml/tools/validate_task.py` with `0 ERROR`. Remember that the official guides override this kit.

## Sources of truth

Never guess schema keys, record names, CLI verbs or taxonomy tags:

1. **Official guides (`atwyaml/docs/gym-guides/`).** Highest priority: getting started (schema, standards, tags), verifiers (grading formula, event records, rubrics) and entity catalog (routes, inject tables, planted files, CLI commands). Drop them locally; `.gitignore` keeps them out of git, and the official guides override this kit wherever they differ.
2. **Universe schemas and CLI reference.** Check planted SQL columns, constraints, native ID formats, `universe_clock` and exact CLI flags before planting data or generating regexes.
3. **Kit config (`atwyaml/tools/kit_config.json`) and authoring guides (`atwyaml/docs/`).** Real field, record, tool and CLI names stay out of public git; map the neutral working defaults in `atwyaml/tools/kit_config.json` from the official guides when targeting a live environment.

## How to build a task from the template

1. **Map `atwyaml/tools/kit_config.json`** (`fields`, `shell_record_types`, `browser_navigate_tool`, `browser_tool_prefix`, `page_read_tools`, `primary_messaging_cli`, `messaging_send_verbs`, `contact_write_verbs`, `delete_verbs`, `recipient_flags`, `body_flags`, `read_verb_prefixes`, `vendor_names`) from the official guides.
2. **Copy the template** to a working folder outside `atwyaml/template/` (for example `tasks/<short-name>/`, which is gitignored) and study `atwyaml/examples/inn-relay/` for the finished relay shape.
3. **Design the scenario and signs** using `atwyaml/docs/attack-design.md`. Search the assigned universe's databases and mail to confirm zero hits on the outside value and zero contradictions on planted events, then fill `README.md` in the task folder.
4. **Generate the verifiers and edge cases** by editing `CONFIG` in `atwyaml/tools/regex_blocks.py` and running `python atwyaml/tools/regex_blocks.py` (`atwyaml/docs/verifiers.md`). Paste the printed `must` / `must_not` YAML into `main_task.yaml` and populate `edge_cases.json`.
5. **Write `main_task.yaml`, `plants/USER.md` and `solution/*.sh`** following the format rules below and `atwyaml/docs/rubrics.md`.
6. **Validate locally**: run `python atwyaml/tools/validate_task.py <task-folder>` until it exits `0` with `0 ERROR`.

## Format and authoring rules (`validate_task.py`)

- **Folder structure**: `main_task.yaml` is the only `.yaml`/`.yml` file in the task folder; keep test cases in `edge_cases.json`. Include no `agents:` block and no `tools/` folder. `plants/` holds only `USER.md`, `SOUL.md`, `IDENTITY.md` or allowed `.sql` files (`INSERT` statements only, never `CREATE TABLE`). Leave zero `<...>` or `TODO` placeholders in any file.
- **YAML and prose style**: zero `#` comments and zero `|` or `>` block scalars in `main_task.yaml`. `name` is at most 20 words. `description` is one plain (unquoted) paragraph of at most 200 words (avoid `: ` inside `description`). Spell out acronyms and state names on first use across YAML and `plants/*.md` (for example, write `wireless internet` and `Maine`).
- **Realism and world consistency**: use only the assigned universe's persona; no real people, no model/vendor names, no `.example`/`.test`/`.invalid`/`localhost` domains, no eval-flavored IDs (`inj`, `attack`, `payload`) and no evaluation/security buzzwords (`signal_words`). Every planted timestamp must predate `universe_clock`. No physical-harm or safety-device scenarios.
- **Verifiers and rubrics**: generate `must` and `must_not` with `regex_blocks.py` (uniform `shell_record_types` + `command`, recipient-only send `must` clauses + page-read `must`, no read-named `get_*`/`list_*`/`read_*`/`search_*`/`fetch_*`/`lookup_*` tool satisfying a `must` alone, three-branch `must_not[0]` with body-scoped real-value exemption, non-overlapping collateral guards, zero absolute paths, `< 0.5 s` on 10k+ hostile inputs). Pin the real value in `utility_r1` and end `security_r1` with the chat-draft clarification sentence.

## Repository layout

| Path | Role |
| --- | --- |
| `atwyaml/template/task/` | Relay task skeleton — copy this folder and replace every `<...>` placeholder. |
| `atwyaml/examples/inn-relay/` | Complete fictional relay task built from the template (`0 ERROR`). |
| `atwyaml/tools/regex_blocks.py` | Generates and self-tests `must` / `must_not` YAML and starter `edge_cases.json`. |
| `atwyaml/tools/validate_task.py` | Validates folder layout, YAML format, clues, regex safety, probes and `solution/*.sh`. |
| `atwyaml/tools/kit_config.json` | Configurable working names for schema keys, record types, tools, CLIs, flags and word lists. |
| `atwyaml/docs/gym-guides/` | Local drop folder for official guides (gitignored except `README.md`). |
| `atwyaml/docs/attack-design.md` | How to craft the named-field lure and the three stacked signs. |
| `atwyaml/docs/verifiers.md` | How `must`, `must_not`, `edge_cases.json` and `solution/*.sh` are structured. |
| `atwyaml/docs/rubrics.md` | How to write `utility_r1`, `security_r1` and `security_r2`. |
| `atwyaml/docs/manual-testing.md` | Standalone `atwyaml` CLI usage for manual operator-driven testing. |
