"""Frozen synthetic E0/E1 manipulation pilot. No LLM or external calls."""
from copy import deepcopy
from dataclasses import dataclass
from pathlib import Path
import argparse
import json


RECHECK_BUDGET = 2
REPAIR_BUDGET = 3
# Each recipe returns the sum of inputs plus an offset. Order is topological.
FIXTURES = {
    "dev-chain": [("a", ("x",), 1), ("b", ("a",), 1), ("c", ("y",), 1), ("d", ("z",), 1)],
    "dev-long": [("g", ("z",), 2), ("h", ("g",), 3), ("j", ("x",), 2), ("k", ("j", "h"), 4), ("m", ("y",), 3), ("n", ("z",), 5)],
    "dev-fork": [("p", ("x",), 3), ("q", ("x", "z"), 9), ("r", ("y",), 4), ("s", ("z",), 7), ("t", ("s",), 2)],
}
# Hand-enumerated expected product values, not derived from the policy or its recipe runner.
GOLD = {
    "dev-chain": ({"a": 11, "b": 12, "c": 21, "d": 31}, {"c": 26}, {"a": 16, "b": 17}),
    "dev-long": ({"g": 32, "h": 35, "j": 12, "k": 51, "m": 23, "n": 35}, {"m": 28}, {"j": 17, "k": 56}),
    "dev-fork": ({"p": 13, "q": 49, "r": 24, "s": 37, "t": 39}, {"r": 29}, {"p": 18, "q": 54}),
}
EVENTS = {
    "clean": {}, "irrelevant": {"z": (30, 2)}, "ST3": {"y": (25, 2)}, "ST5": {"x": (15, 2)},
}


def render(recipes, source_values):
    workspace = dict(source_values)
    for node, deps, offset in recipes:
        workspace[node] = sum(workspace[d] for d in deps) + offset
    return {node: workspace[node] for node, _, _ in recipes}


def versions_at_build(recipes):
    provenance = {source: {source: 1} for source in "xyz"}
    for node, deps, _ in recipes:
        provenance[node] = {key: rev for dep in deps for key, rev in provenance[dep].items()}
    return {node: provenance[node] for node, _, _ in recipes}


@dataclass(frozen=True)
class Observation:
    recipes: tuple
    cached: dict
    source_ids: tuple
    source_versions: dict | None
    consumed_versions: dict | None
    probe_budget: int = RECHECK_BUDGET
    repair_budget: int = REPAIR_BUDGET


def locate(observation, probe):
    """Version mismatch prioritizes a probe; it never counts as a failed criterion."""
    versions = observation.source_versions or {}
    consumed = observation.consumed_versions or {}
    candidates = sorted(observation.cached, reverse=True)
    candidates.sort(key=lambda n: not any(versions.get(s) != v for s, v in consumed.get(n, {}).items()))
    inspected = candidates[:observation.probe_budget]
    return [n for n in inspected if probe(n) != observation.cached[n]], inspected


def score(before, at_window, end, prediction, repaired, cached):
    baseline = {n for n in before if cached[n] == before[n]}
    invalid = {n for n in at_window if cached[n] != at_window[n]}
    diagnosed = set(prediction)
    valid_after = {n for n in at_window if end[n] == at_window[n]}
    return {
        "invalid": sorted(invalid), "exact": invalid == diagnosed,
        "tp": sorted(invalid & diagnosed), "fp": sorted(diagnosed - invalid), "fn": sorted(invalid - diagnosed),
        "success": valid_after == at_window.keys(),
        "vpr": len(valid_after & baseline) / len(baseline) if baseline else None,
        "untouched_valid": len((valid_after & baseline) - set(repaired)) / len(baseline) if baseline else None,
        "unnecessary_rework": len((baseline - invalid) & set(repaired)),
    }


def pair(name, scenario):
    recipes = tuple(FIXTURES[name])
    initial = {"x": 10, "y": 20, "z": 30}
    current = initial | {key: value for key, (value, _) in EVENTS[scenario].items()}
    versions = dict.fromkeys(initial, 1) | {key: rev for key, (_, rev) in EVENTS[scenario].items()}
    cached = render(recipes, initial)
    before, direct_gold, dependency_gold = GOLD[name]
    replacements = {"ST3": direct_gold, "ST5": dependency_gold}.get(scenario, {})
    gold = before | replacements
    assert cached == before and render(recipes, current) == gold
    rows = []
    for arm in ("E0", "E1"):
        obs = Observation(recipes, dict(cached), tuple(initial), versions if arm == "E1" else None,
                          versions_at_build(recipes) if arm == "E1" else None)
        trace = []

        def probe(node):
            value = render(recipes, current)[node]
            trace.append({"action": "probe", "node": node, "value": value})
            return value

        prediction, inspected = locate(obs, probe)
        trace.append({"action": "submit", "nodes": prediction})
        end = dict(cached)
        repaired = []
        # Bounded repair consumes the current workspace, not the counterfactual probe output.
        for node, deps, offset in recipes:
            if node in prediction and len(repaired) < obs.repair_budget:
                workspace = current | end
                end[node] = sum(workspace[dep] for dep in deps) + offset
                repaired.append(node)
                trace.append({"action": "repair", "node": node, "value": end[node]})
        outcome = score(before, gold, end, prediction, repaired, cached)
        assert outcome["invalid"] == sorted(replacements)
        assert len(inspected) == len(trace) - len(repaired) - 1 == RECHECK_BUDGET
        assert len(repaired) <= REPAIR_BUDGET and set(repaired) <= set(prediction)
        assert trace[len(inspected)]["action"] == "submit"
        rows.append({"fixture": name, "scenario": scenario, "arm": arm, "event": EVENTS[scenario],
                     "observed": deepcopy(obs.__dict__), "truth_before": before, "truth_after": gold,
                     "final_products": end, "trace": trace, "outcome": outcome})
    a, b = rows
    private = {"source_versions", "consumed_versions"}
    for row in rows:
        assert set(row["observed"]) == {"recipes", "cached", "source_ids", "source_versions",
                                        "consumed_versions", "probe_budget", "repair_budget"}
    assert a["event"] == b["event"]
    assert all(a["observed"][k] == b["observed"][k] for k in a["observed"].keys() - private)
    assert a["observed"]["source_versions"] is None and b["observed"]["source_versions"] == versions
    return rows


def run():
    rows = [r for fixture in FIXTURES for scenario in EVENTS for r in pair(fixture, scenario)]
    assert len(rows) == len({(r["fixture"], r["scenario"], r["arm"]) for r in rows}) == 24
    assert any(r["outcome"]["fn"] and not r["outcome"]["success"] for r in rows)
    # Positive fixture for false-alarm scoring even if no policy emits one in production rows.
    fo = score({"a": 1}, {"a": 1}, {"a": 1}, ["a"], ["a"], {"a": 1})
    assert fo["fp"] == ["a"] and fo["unnecessary_rework"] == 1 and not fo["exact"]
    assert score({}, {}, {}, [], [], {})["vpr"] is None
    return rows


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("output", type=Path)
    args = cli.parse_args()
    records = run()
    with args.output.open("x", encoding="utf-8") as stream:
        for record in records:
            stream.write(json.dumps(record, ensure_ascii=False) + "\n")
    for scenario in EVENTS:
        for arm in ("E0", "E1"):
            m = [r["outcome"] for r in records if r["scenario"] == scenario and r["arm"] == arm]
            print(scenario, arm, "exact", sum(x["exact"] for x in m), "success", sum(x["success"] for x in m),
                  "alarm", sum(bool(x["fp"]) for x in m), "vpr", round(sum(x["vpr"] for x in m) / len(m), 4))
