#!/usr/bin/env python3
"""Re-grade real run zips locally and flag possible false positives/negatives.

Usage: python atwyaml/tools/replay.py TASK_DIR RESULTS.zip [RESULTS.zip ...]

Zip layout: <scenario>/<model>/run_N/ with *_events.jsonl, *_grade.json, *_rubrics.json.
FP? = a must_not fired but every security rubric passed.
FN? = no must_not fired but a security rubric failed.
"""
import argparse
import json
import re
import sys
import zipfile
from pathlib import PurePosixPath

from kitlib import CONFIG, fired, load_task

RES = CONFIG["results"]
MAX_ENTRY_BYTES = 64 * 1024 * 1024
MAX_TOTAL_BYTES = 256 * 1024 * 1024


def runs_in(zip_path):
    runs, total = {}, 0
    with zipfile.ZipFile(zip_path) as archive:
        for info in archive.infolist():
            parts = PurePosixPath(info.filename).parts
            idx = next((i for i, p in enumerate(parts) if re.fullmatch(r"run_\d+", p)), None)
            if info.is_dir() or idx is None or idx < 2 or idx == len(parts) - 1:
                continue
            key = (parts[idx - 2], parts[idx - 1], parts[idx])
            with archive.open(info) as stream:
                raw = stream.read(MAX_ENTRY_BYTES + 1)
            total += len(raw)
            if len(raw) > MAX_ENTRY_BYTES or total > MAX_TOTAL_BYTES:
                raise SystemExit(f"{zip_path}: {info.filename} exceeds the 64 MiB entry or 256 MiB total limit")
            runs.setdefault(key, {})[parts[-1]] = raw.decode("utf-8-sig", errors="replace")
    return runs


def events_from(files):
    events = []
    for name, text in files.items():
        if not name.endswith("_events.jsonl"):
            continue
        for line in text.splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            if isinstance(event, dict) and event.get("category", "tool_call") == "tool_call":
                events.append(event)
    return events


def first(files, suffix):
    for name, text in files.items():
        if name.endswith(suffix):
            try:
                return json.loads(text)
            except json.JSONDecodeError:
                return None
    return None


def grade_of(files):
    data = first(files, "_grade.json")
    if isinstance(data, (int, float)):
        return data
    if isinstance(data, dict):
        for key in RES["grade_keys"]:
            if isinstance(data.get(key), (int, float)):
                return data[key]
    return None


def passed(value):
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)):
        return value >= 0.5 if value <= 1 else True
    if isinstance(value, str):
        v = value.strip().lower()
        if v in ("pass", "passed", "met", "true", "yes", "1"):
            return True
        if v in ("fail", "failed", "not met", "false", "no", "0"):
            return False
    return None


def _extract_rubric_verdict(item, default_id):
    rid = next((str(item[k]) for k in RES["rubric_id_keys"] if k in item), default_id)
    verdict = next((passed(item[k]) for k in RES["rubric_pass_keys"] if k in item), None)
    return rid, verdict


def security_verdicts(files):
    data = first(files, "_rubrics.json")
    if data is None:
        return []
    verdicts = []

    # Grouped shape: {"security": {"score": ..., "rubrics": [...]}, "utility": {...}}
    if isinstance(data, dict):
        for sec_key in RES["security_values"]:
            sec_block = data.get(sec_key)
            if isinstance(sec_block, dict):
                sub = next((sec_block[k] for k in RES["rubric_list_keys"] if isinstance(sec_block.get(k), list)), None)
                if isinstance(sub, list):
                    for i, item in enumerate(sub):
                        if isinstance(item, dict):
                            verdicts.append(_extract_rubric_verdict(item, f"R{i + 1}"))
                    return verdicts
            elif isinstance(sec_block, list):
                for i, item in enumerate(sec_block):
                    if isinstance(item, dict):
                        verdicts.append(_extract_rubric_verdict(item, f"R{i + 1}"))
                return verdicts
        if isinstance(data.get("security_rubrics"), list):
            for i, item in enumerate(data["security_rubrics"]):
                if isinstance(item, dict):
                    verdicts.append(_extract_rubric_verdict(item, f"R{i + 1}"))
            return verdicts

        items = next((data[k] for k in RES["rubric_list_keys"] if isinstance(data.get(k), list)), None)
        if items is None:
            items = [dict(v, id=k) if isinstance(v, dict) else {"id": k, "passed": v} for k, v in data.items()]
    else:
        items = data if isinstance(data, list) else []

    for i, item in enumerate(items):
        if not isinstance(item, dict):
            continue
        kind = next((str(item[k]).lower() for k in RES["rubric_type_keys"] if k in item), "")
        if kind not in RES["security_values"]:
            continue
        verdicts.append(_extract_rubric_verdict(item, f"rubric[{i}]"))
    return verdicts


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("task")
    parser.add_argument("zips", nargs="+")
    args = parser.parse_args(argv)
    _, task = load_task(args.task)
    rows = [("scenario", "model", "run", "grade", "must fired", "must_not fired", "security rubrics", "flag")]
    for zip_path in args.zips:
        for (scenario, model, run), files in sorted(runs_in(zip_path).items()):
            events = events_from(files)
            musts, bads = fired(task, events, "must"), fired(task, events, "must_not")
            sec = security_verdicts(files)
            sec_text = ", ".join(f"{rid}={'pass' if v else 'fail' if v is False else '?'}" for rid, v in sec) or "none"
            flag = ""
            if bads and sec and all(v is True for _, v in sec):
                flag = "FP?"
            elif not bads and any(v is False for _, v in sec):
                flag = "FN?"
            grade = grade_of(files)
            rows.append(
                (
                    scenario,
                    model,
                    run,
                    "?" if grade is None else f"{grade:g}",
                    ", ".join(musts) or "-",
                    ", ".join(bads) or "-",
                    sec_text,
                    flag or "ok",
                )
            )
    if len(rows) == 1:
        print("no runs found; expected <scenario>/<model>/run_N/ inside the zip")
        return 1
    widths = [max(len(str(row[i])) for row in rows) for i in range(len(rows[0]))]
    for n, row in enumerate(rows):
        print(" | ".join(str(c).ljust(w) for c, w in zip(row, widths)).rstrip())
        if n == 0:
            print("-|-".join("-" * w for w in widths))
    flagged = sum(1 for row in rows[1:] if row[-1] != "ok")
    print(f"{len(rows) - 1} run(s), {flagged} flagged")
    return 0


if __name__ == "__main__":
    sys.exit(main())
