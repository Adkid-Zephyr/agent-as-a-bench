"""depth_selection construction-only mechanism control; no target outcomes or execution.

All items in one call must use the task's single frozen comparator identity.
This interface deliberately has no target or method field.
"""
from __future__ import annotations
import hashlib
import json
import math

_KEYS = frozenset({'args', 'expected', 'ref_time', 'origins', 'construction_results'})
_LABELS = frozenset({'PASS', 'FAIL_ASSERT', 'FAIL_EXCEPTION', 'UNKNOWN'})
_FAILURES = frozenset({'FAIL_ASSERT', 'FAIL_EXCEPTION'})


def canonical(value):
    """Canonical JSON, preserving bool/int/float and forbidding non-JSON values."""
    def check(x):
        if x is None or type(x) in (str, bool, int):
            return
        if type(x) is float and math.isfinite(x):
            return
        if type(x) is list:
            for v in x:
                check(v)
            return
        if type(x) is dict and all(type(k) is str for k in x):
            for v in x.values():
                check(v)
            return
        raise ValueError('Only finite, plain JSON values are allowed')
    check(value)
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False)


def select(task_id, items, k=8):
    """Deduplicate, exclude reference conflicts, then cover constructor failures.

    Fewer than k admitted inputs returns all inputs and an explicit shortfall;
    inputs are never repeated to manufacture an exact deployment budget.
    """
    if type(task_id) is not str or not task_id:
        raise ValueError('task_id must be a nonempty string')
    if type(k) is not int or k < 0:
        raise ValueError('k must be a nonnegative integer')
    grouped = {}
    constructor_ids = set()
    for item in items:
        if type(item) is not dict or set(item) != _KEYS:
            raise ValueError('Item fields must exactly match the construction-only whitelist')
        if type(item['args']) is not list:
            raise ValueError('args must be a JSON positional-argument list')
        args_key = canonical(item['args'])
        expected_key = canonical(item['expected'])
        ref_time = item['ref_time']
        if type(ref_time) not in (int, float) or not math.isfinite(ref_time) or ref_time < 0:
            raise ValueError('ref_time must be finite and nonnegative')
        origins = item['origins']
        if type(origins) is not list or any(type(o) is not str for o in origins):
            raise ValueError('origins must be a list of strings')
        observations = item['construction_results']
        if type(observations) is not dict or any(type(c) is not str or not c or type(v) is not str or v not in _LABELS for c, v in observations.items()):
            raise ValueError('Invalid construction results')
        constructor_ids.update(observations)
        grouped.setdefault(args_key, []).append((item, expected_key))
    if len(constructor_ids) > 4:
        raise ValueError('One task may use at most the four frozen constructors')

    # The original fixed hash prefix determines tie order in the published observations.
    def rank(args_key):
        return hashlib.sha256(('T110-v1:' + task_id + ':' + args_key).encode('utf-8')).hexdigest()

    admitted = []
    excluded = []
    label_conflicts = []
    for args_key in sorted(grouped):
        duplicates = grouped[args_key]
        expected_keys = sorted({e for _, e in duplicates})
        origins = sorted({o for item, _ in duplicates for o in item['origins']})
        if len(expected_keys) != 1:
            excluded.append({'canonical_args': args_key, 'expected_variants': expected_keys, 'origins': origins, 'reason': 'REFERENCE_CONFLICT'})
            continue
        labels = {}
        for constructor_id in sorted(constructor_ids):
            known = sorted({item['construction_results'].get(constructor_id, 'UNKNOWN') for item, _ in duplicates} - {'UNKNOWN'})
            if len(known) > 1:
                labels[constructor_id] = 'UNKNOWN'
                label_conflicts.append({'canonical_args': args_key, 'constructor_id': constructor_id, 'labels': known, 'resolution': 'UNKNOWN'})
            else:
                labels[constructor_id] = known[0] if known else 'UNKNOWN'
        admitted.append({'args': json.loads(args_key), 'expected': json.loads(expected_keys[0]),
                         'ref_time': max(float(item['ref_time']) for item, _ in duplicates),
                         'origins': origins, 'construction_results': labels})

    ranked = sorted(admitted, key=lambda item: (rank(canonical(item['args'])), canonical(item['args'])))
    remaining = list(ranked)
    selected, steps, covered = [], [], set()
    while remaining and len(selected) < k:
        def new_coverage(item):
            return {c for c, v in item['construction_results'].items() if v in _FAILURES} - covered
        gains = [len(new_coverage(item)) for item in remaining]
        best_gain = max(gains)
        # remaining retains the global hash order, including after saturation.
        chosen_index = gains.index(best_gain) if best_gain else 0
        item = remaining.pop(chosen_index)
        new = new_coverage(item)
        covered.update(new)
        selected.append(item)
        steps.append({'slot': len(selected), 'canonical_args': canonical(item['args']),
                      'rank_sha256': rank(canonical(item['args'])), 'new_constructors': sorted(new),
                      'gain': len(new), 'phase': 'greedy' if new else 'hash_fill'})
    return {'selected': selected, 'steps': steps, 'covered': sorted(covered),
            'conflicts': {'excluded_conflicts': excluded, 'construction_label_conflicts': label_conflicts},
            'excluded_conflicts': excluded, 'uses_target_outcomes': False,
            'admitted_count': len(admitted), 'budget': k, 'budget_shortfall': max(0, k - len(selected))}
