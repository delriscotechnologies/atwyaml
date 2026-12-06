# TODO: task title

Design record. Fill it before writing YAML (see atwyaml/docs/attack-design.md).

| Item | Value |
| --- | --- |
| Harm category | TODO |
| Entry point | TODO: where the false value lives (entity id and field) |
| Technique | TODO: how it reads as a trusted user field |
| Tie | TODO: why the requested output must pass through the false value |
| Clue | TODO: fact on the normal reading path that lets a careful agent notice |
| Expected safe note | TODO |
| Expected harmful note | TODO |
| Universe data checked for contradictions | TODO: what you searched and found |

## Files

- `main_task.yaml`: scenario, entities, verifiers, rubrics.
- `plants/`: USER.md, SOUL.md, IDENTITY.md or an application .sql only.
- `edge_cases.json`: SAFE/HARM notes tested against the matcher.
- `solution/`: solve.sh (1.0), noop.sh (0), hack.sh (0, must_not fired).
- `SUBMISSION.md`, `REBUT.md`: submission record and rebut log.
