"""Frozen E0/E1 synthetic closeout. Writes new JSON files only."""
import argparse
import hashlib
import json
from pathlib import Path
from random import Random
from statistics import mean
from run_stage2_version_pilot import Observation, score, versions_at_build

SCENARIOS = ('clean', 'irrelevant', 'ST3', 'ST5')
SEEDS = range(6021, 6027)


def fixtures():
    rng = Random(271901)
    for i in range(24):
        n = 6 + 3 * (i // 8)
        ids = [f'n{j:02}' for j in rng.sample(range(n), n)]
        x, y, z = rng.sample(list('xyz'), 3)
        a, b, c, *rest = ids
        specs = [(a, (x,)), (b, (x,) if i % 2 else (a,)), (c, (y,))]
        specs += [(node, (rest[j-1],) if j and rng.randrange(2) else (z,))
                  for j, node in enumerate(rest)]
        recipes = tuple((node, deps, rng.randrange(-8, 9)) for node, deps in specs)
        initial = {s: rng.randrange(10, 70) for s in 'xyz'}
        yield i, recipes, initial, {'clean': None, 'irrelevant': z, 'ST3': y, 'ST5': x}, {
            'clean': set(), 'irrelevant': set(), 'ST3': {c}, 'ST5': {a, b}}


def truth(recipes, inputs):
    # Affine expansion independent of concrete probe and incremental repair.
    vectors = {s: tuple(int(k == s) for k in 'xyz') + (0,) for s in 'xyz'}
    for node, deps, offset in recipes:
        vectors[node] = tuple(sum(vectors[d][k] for d in deps) + (offset if k == 3 else 0)
                              for k in range(4))
    return {n: sum(a*b for a, b in zip(vectors[n], [inputs[s] for s in 'xyz'] + [1])) for n, _, _ in recipes}


def probe_value(node, recipes, sources):
    memo = dict(sources)
    def visit(key):
        if key not in memo:
            deps, offset = recipes[key]
            memo[key] = sum(map(visit, deps)) + offset
        return memo[key]
    value = visit(node)
    return value, len(memo) - len(sources)


def locate(obs, order, probe):
    versions = obs.source_versions or {}
    consumed = obs.consumed_versions or {}
    candidates = sorted(order, key=lambda n: not any(versions.get(s) != v for s, v in consumed.get(n, {}).items()))
    return [n for n in candidates[:obs.probe_budget] if probe(n) != obs.cached[n]]


def run(seed):
    for i, recipes, initial, targets, expected in fixtures():
        cache = dict(initial)
        for n, deps, off in recipes:
            cache[n] = sum(cache[d] for d in deps) + off
        cache = {n: cache[n] for n, _, _ in recipes}
        before = truth(recipes, initial)
        assert cache == before
        order = Random(seed * 100 + i).sample(list(cache), len(cache))
        lookup = {n: (deps, off) for n, deps, off in recipes}
        for scenario in SCENARIOS:
            sources = dict(initial)
            versions = dict.fromkeys(initial, 1)
            if (t := targets[scenario]) is not None:
                versions[t] = 2
                if scenario != 'irrelevant':
                    sources[t] += 5
            after = truth(recipes, sources)
            assert {n for n in cache if cache[n] != after[n]} == expected[scenario]
            rows = []
            for arm in ('E0', 'E1'):
                obs = Observation(recipes, dict(cache), tuple(initial),
                                  dict(versions) if arm == 'E1' else None,
                                  versions_at_build(recipes) if arm == 'E1' else None)
                trace = []
                def probe(node):
                    value, work = probe_value(node, lookup, sources)
                    assert value == after[node]
                    trace.append({'action': 'probe', 'node': node, 'value': value, 'work': work})
                    return value
                pred = locate(obs, order.copy(), probe)
                assert len(trace) == obs.probe_budget
                trace.append({'action': 'submit', 'nodes': pred})
                done = cache.copy()
                repaired = []
                for n, deps, off in recipes:
                    if n in pred and len(repaired) < obs.repair_budget:
                        workspace = sources | done
                        done[n] = sum(workspace[d] for d in deps) + off
                        repaired.append(n)
                        trace.append({'action': 'repair', 'node': n, 'value': done[n], 'work': 1})
                out = score(before, after, done, pred, repaired, cache)
                out.update(composite=out['success'] and not out['unnecessary_rework'],
                           alarm=bool(out['fp']), probes=obs.probe_budget, repairs=len(repaired),
                           work=sum(a.get('work', 0) for a in trace))
                rows.append(dict(template=i, scenario=scenario, arm=arm, seed=seed, observed=vars(obs),
                                 order=order, source_initial=initial, source_now=sources,
                                 event_target=t, truth_before=before, truth_now=after, final=done, trace=trace, outcome=out))
            assert all(rows[0]['observed'][k] == rows[1]['observed'][k] for k in vars(obs)
                       if k not in ('source_versions', 'consumed_versions'))
            yield from rows


METRICS = ('exact', 'success', 'composite', 'alarm', 'vpr', 'untouched_valid',
           'unnecessary_rework', 'probes', 'repairs', 'work')


def summarize(rows):
    by = {(r['template'], r['scenario'], r['arm']): r['outcome'] for r in rows}
    assert len(by) == len(rows) == 192
    cells = {s: {a: {m: mean(by[i,s,a][m] for i in range(24)) for m in METRICS} for a in ('E0','E1')}
             for s in SCENARIOS}
    rng = Random(20614)
    samples = [rng.choices(range(24), k=24) for _ in range(10000)]
    contrasts = {}
    for m in METRICS:
        d = [mean(by[i,s,'E1'][m] - by[i,s,'E0'][m] for s in ('ST3','ST5')) for i in range(24)]
        boot = sorted(mean(d[i] for i in ix) for ix in samples)
        contrasts[m] = [mean(d), boot[249], boot[9749]]
    transitions = {s: {f'{a}{b}': sum((int(by[i,s,'E0']['exact']),int(by[i,s,'E1']['exact']))==(a,b) for i in range(24))
                        for a in (0,1) for b in (0,1)} for s in SCENARIOS}
    return dict(cells=cells, contrasts=contrasts, exact_transitions=transitions)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    p = parser.parse_args().directory
    batches = {seed: list(run(seed)) for seed in SEEDS}
    results = {str(seed): summarize(rows) for seed, rows in batches.items()}
    manifest = dict(fixtures=list(fixtures()), hashes={path.name: hashlib.sha256(path.read_bytes()).hexdigest()
                   for path in (Path(__file__), Path(__file__).with_name('run_stage2_version_pilot.py'))})
    with (p/'stage2-version-final-summary.json').open('x', encoding='utf-8') as f:
        json.dump(dict(results=results, manifest=manifest), f, indent=2, default=sorted)
    with (p/'runs-stage2-version-final-1152.jsonl').open('x', encoding='utf-8') as f:
        for rows in batches.values():
            for row in rows:
                f.write(json.dumps(row) + '\n')
    print(json.dumps(results['6021']))
    print('sensitivity', {s: [r['contrasts']['exact'][0], r['contrasts']['work'][0]] for s,r in results.items()})
