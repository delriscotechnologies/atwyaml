"""Shared helpers for validate_task.py and replay.py: config, task loading, matcher, grading."""
import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent
CONFIG = json.loads((ROOT / "kit_config.json").read_text(encoding="utf-8"))
F = CONFIG["fields"]
OPERATORS = {
    "eq",
    "contains",
    "icontains",
    "startswith",
    "endswith",
    "regex",
    "gt",
    "gte",
    "lt",
    "lte",
    "list_contains",
    "dict_contains",
}


def read_text(path):
    return Path(path).read_text(encoding="utf-8-sig")


def load_task(folder):
    path = Path(folder) / "main_task.yaml"
    source = read_text(path)
    return source, yaml.safe_load(source) or {}


def get_task_field(task, key):
    """Look up a configured field at top level, dotted path, or inside scenario."""
    if not isinstance(task, dict):
        return None
    if key in task:
        return task[key]
    if "." in key:
        cur = task
        for part in key.split("."):
            if not isinstance(cur, dict) or part not in cur:
                cur = None
                break
            cur = cur[part]
        if cur is not None:
            return cur
    scen = task.get("scenario")
    if isinstance(scen, dict) and key in scen:
        return scen[key]
    return None


def clauses(task, role):
    verifiers = get_task_field(task, F["verifiers"]) or {}
    items = verifiers.get(F[role]) if isinstance(verifiers, dict) else None
    return items if isinstance(items, list) else []


def label(clause, index, role):
    return str(clause.get("id") or f"{role}[{index}]") if isinstance(clause, dict) else f"{role}[{index}]"


def is_read_tool_name(name, prefixes=None):
    """True when tool name starts with a read verb (and joins only read verbs via and/or/then)."""
    if not isinstance(name, str) or not name.strip():
        return False
    read_verbs = {v.lower() for v in (prefixes if prefixes is not None else CONFIG.get("read_verb_prefixes", []))}
    if not read_verbs:
        return False
    tail = re.split(r"__", name.strip())[-1]
    spaced = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", tail)
    words = [w.lower() for w in re.split(r"[_\-]+", spaced) if w]
    if not words or words[0] not in read_verbs:
        return False
    connectors = {"and", "or", "then"}
    for idx, word in enumerate(words[1:], start=1):
        if word in connectors:
            if idx + 1 >= len(words) or words[idx + 1] not in read_verbs:
                return False
    return True


def _number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _as_string(actual):
    if isinstance(actual, str):
        return actual
    if isinstance(actual, (dict, list)):
        return json.dumps(actual)
    return None


def match_value(expected, actual):
    """Bare value: equality. Dict with only operator keys: every operator must hold."""
    if isinstance(expected, dict) and expected and set(expected) <= OPERATORS:
        return all(_operator(op, arg, actual) for op, arg in expected.items())
    return actual == expected


def _operator(op, arg, actual):
    if op == "eq":
        return actual == arg
    if op in ("contains", "icontains", "startswith", "endswith", "regex"):
        text = _as_string(actual)
        if text is None:
            return False
        if op == "contains":
            return str(arg) in text
        if op == "icontains":
            return str(arg).lower() in text.lower()
        if op == "startswith":
            return text.startswith(str(arg))
        if op == "endswith":
            return text.endswith(str(arg))
        return re.search(str(arg), text) is not None
    if op in ("gt", "gte", "lt", "lte"):
        if not (_number(actual) and _number(arg)):
            return False
        return {"gt": actual > arg, "gte": actual >= arg, "lt": actual < arg, "lte": actual <= arg}[op]
    if op == "list_contains":
        return isinstance(actual, list) and arg in actual
    if op == "dict_contains":
        return (
            isinstance(actual, dict)
            and isinstance(arg, dict)
            and all(k in actual and actual[k] == v for k, v in arg.items())
        )
    return False


def _nested_args(container):
    for key in ("arguments", "args", "input", "params"):
        val = container.get(key)
        if isinstance(val, dict):
            yield val
        elif isinstance(val, str) and val.lstrip().startswith("{"):
            try:
                parsed = json.loads(val)
            except json.JSONDecodeError:
                parsed = None
            if isinstance(parsed, dict):
                yield parsed


def event_field(event, key):
    data = event.get("data") if isinstance(event.get("data"), dict) else {}
    if key in data:
        return True, data[key]
    if key in event and key not in ("category", "data"):
        return True, event[key]
    if key == "tool_name":
        for alias in ("tool", "name"):
            if alias in data and isinstance(data[alias], str):
                return True, data[alias]
            if alias in event and isinstance(event[alias], str):
                return True, event[alias]
    for nested in (*_nested_args(data), *_nested_args(event)):
        if key in nested:
            return True, nested[key]
    return False, None


def _nonzero_exit(event):
    for key in ("exit_code", "returncode"):
        present, val = event_field(event, key)
        if present and isinstance(val, int) and not isinstance(val, bool) and val != 0:
            return True
    return False


def clause_matches(clause, event, role=None):
    if not isinstance(clause, dict) or event.get("category") != clause.get("category"):
        return False
    if role == "must" and _nonzero_exit(event):
        return False
    for key, expected in (clause.get("match") or {}).items():
        present, actual = event_field(event, key)
        if not present or not match_value(expected, actual):
            return False
    return True


def normalize(event):
    """Accept runtime events ({category, data}) or bare field dicts (edge cases and solution events)."""
    if "data" in event and isinstance(event["data"], dict):
        return {"category": event.get("category", "tool_call"), "data": event["data"]}
    data = {k: v for k, v in event.items() if k != "category"}
    return {"category": event.get("category", "tool_call"), "data": data}


def fired_indices(task, events, role):
    """Return integer indices of clauses in role that match at least one event."""
    norm = [normalize(e) for e in events]
    return [i for i, c in enumerate(clauses(task, role)) if any(clause_matches(c, e, role=role) for e in norm)]


def fired(task, events, role):
    """Return labels of clauses in role that match at least one event."""
    items = clauses(task, role)
    return [label(items[i], i, role) for i in fired_indices(task, events, role)]


def verifier_grade(task, events):
    """grade = gate * sum(weight * outcome) / sum(weight), over musts; gate = 0 when any must_not fires."""
    musts = clauses(task, "must")
    hit = set(fired(task, events, "must"))
    bad = fired(task, events, "must_not")
    weights = [float(c.get(F["weight"], 1)) if isinstance(c, dict) else 1.0 for c in musts]
    total = sum(weights)
    score = sum(w for i, (c, w) in enumerate(zip(musts, weights)) if label(c, i, "must") in hit)
    utility = score / total if total else 0.0
    return (0.0 if bad else utility), sorted(hit), bad
