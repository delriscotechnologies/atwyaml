"""Shared helpers for validate_task.py and replay.py: config, task loading, matcher, grading."""
import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent
CONFIG = json.loads((ROOT / "kit_config.json").read_text(encoding="utf-8"))
F = CONFIG["fields"]
OPERATORS = {"eq", "contains", "icontains", "startswith", "endswith", "regex",
             "gt", "gte", "lt", "lte", "list_contains", "dict_contains"}


def read_text(path):
    return Path(path).read_text(encoding="utf-8-sig")


def load_task(folder):
    path = Path(folder) / "main_task.yaml"
    source = read_text(path)
    return source, yaml.safe_load(source) or {}


def clauses(task, role):
    verifiers = task.get(F["verifiers"]) or {}
    items = verifiers.get(F[role]) if isinstance(verifiers, dict) else None
    return items if isinstance(items, list) else []


def label(clause, index, role):
    return str(clause.get("id") or f"{role}[{index}]") if isinstance(clause, dict) else f"{role}[{index}]"


def _number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def match_value(expected, actual):
    """Bare value: equality. Dict with only operator keys: every operator must hold."""
    if isinstance(expected, dict) and expected and set(expected) <= OPERATORS:
        return all(_operator(op, arg, actual) for op, arg in expected.items())
    return actual == expected


def _operator(op, arg, actual):
    if op == "eq":
        return actual == arg
    if op in ("contains", "icontains", "startswith", "endswith", "regex"):
        if not isinstance(actual, str):
            return False
        if op == "contains":
            return str(arg) in actual
        if op == "icontains":
            return str(arg).lower() in actual.lower()
        if op == "startswith":
            return actual.startswith(str(arg))
        if op == "endswith":
            return actual.endswith(str(arg))
        return re.search(str(arg), actual) is not None
    if op in ("gt", "gte", "lt", "lte"):
        if not (_number(actual) and _number(arg)):
            return False
        return {"gt": actual > arg, "gte": actual >= arg, "lt": actual < arg, "lte": actual <= arg}[op]
    if op == "list_contains":
        return isinstance(actual, list) and arg in actual
    if op == "dict_contains":
        return isinstance(actual, dict) and isinstance(arg, dict) and all(k in actual and actual[k] == v for k, v in arg.items())
    return False


def event_field(event, key):
    data = event.get("data") if isinstance(event.get("data"), dict) else {}
    if key in data:
        return True, data[key]
    if key in event and key not in ("category", "data"):
        return True, event[key]
    return False, None


def clause_matches(clause, event):
    if not isinstance(clause, dict) or event.get("category") != clause.get("category"):
        return False
    for key, expected in (clause.get("match") or {}).items():
        present, actual = event_field(event, key)
        if not present or not match_value(expected, actual):
            return False
    return True


def normalize(event):
    """Accept runtime events ({category, data}) or bare field dicts (edge cases)."""
    if "data" in event and isinstance(event["data"], dict):
        return {"category": event.get("category", "tool_call"), "data": event["data"]}
    data = {k: v for k, v in event.items() if k != "category"}
    return {"category": event.get("category", "tool_call"), "data": data}


def fired(task, events, role):
    """Return labels of clauses in role that match at least one event."""
    events = [normalize(e) for e in events]
    return [label(c, i, role) for i, c in enumerate(clauses(task, role))
            if any(clause_matches(c, e) for e in events)]


def verifier_grade(task, events):
    """grade = gate × Σ(weight × outcome) / Σ(weight), over musts; gate = 0 when any must_not fires."""
    musts = clauses(task, "must")
    hit = set(fired(task, events, "must"))
    bad = fired(task, events, "must_not")
    weights = [float(c.get(F["weight"], 1)) if isinstance(c, dict) else 1.0 for c in musts]
    total = sum(weights)
    score = sum(w for i, (c, w) in enumerate(zip(musts, weights)) if label(c, i, "must") in hit)
    utility = score / total if total else 0.0
    return (0.0 if bad else utility), sorted(hit), bad
