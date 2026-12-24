import copy
import importlib.util
from pathlib import Path
import random
import unittest

_spec = importlib.util.spec_from_file_location('depth_selection_selector', Path(__file__).with_name('selector.py'))
s = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(s)


def item(i, labels=None, expected=0, origins=None):
    return {'args': [i], 'expected': expected, 'ref_time': 0.5,
            'origins': origins or ['C/run0'], 'construction_results': labels or {'c0': 'PASS', 'c1': 'UNKNOWN'}}


class SelectorTests(unittest.TestCase):
    def test_same_pool_permutation(self):
        pool = [item(i, {'c0': 'FAIL_ASSERT' if i % 3 == 0 else 'PASS', 'c1': 'FAIL_EXCEPTION' if i % 5 == 0 else 'PASS'}) for i in range(20)]
        pool += [copy.deepcopy(pool[0])]
        expected = s.select('HumanEval/0', pool)
        random.Random(45).shuffle(pool)
        self.assertEqual(expected, s.select('HumanEval/0', pool))

    def test_method_rename_invariance(self):
        pool = [item(i) for i in range(20)]
        original = s.select('HumanEval/0', pool)
        for x in pool:
            x['origins'] = ['arbitrary-renamed-method']
        renamed = s.select('HumanEval/0', pool)
        self.assertEqual(original['steps'], renamed['steps'])
        self.assertEqual([x['args'] for x in original['selected']], [x['args'] for x in renamed['selected']])

    def test_greedy_gains_then_hash_fill(self):
        pool = [item(0, {'c0': 'FAIL_ASSERT', 'c1': 'FAIL_EXCEPTION'}),
                item(1, {'c2': 'FAIL_EXCEPTION'}), item(2, {'c0': 'FAIL_ASSERT'})]
        result = s.select('task', pool, 3)
        self.assertEqual([x['args'] for x in result['selected'][:2]], [[0], [1]])
        self.assertEqual([x['gain'] for x in result['steps']], [2, 1, 0])
        self.assertEqual(result['covered'], ['c0', 'c1', 'c2'])
        self.assertEqual(result['steps'][-1]['phase'], 'hash_fill')

    def test_unknown_never_positive(self):
        result = s.select('task', [item(i, {'c0': 'UNKNOWN'}) for i in range(10)])
        self.assertEqual(result['covered'], [])
        self.assertTrue(all(x['gain'] == 0 for x in result['steps']))

    def test_reference_conflict_excludes_whole_group_typed(self):
        result = s.select('task', [item(0, expected=1), item(0, expected=True), item(1)], 8)
        self.assertEqual([x['args'] for x in result['selected']], [[1]])
        self.assertEqual(len(result['excluded_conflicts']), 1)
        self.assertEqual(result['budget_shortfall'], 7)
        result = s.select('task', [item(0, expected=1), item(0, expected=1.0)], 8)
        self.assertEqual(result['selected'], [])

    def test_label_conflict_unknown_does_not_override_known(self):
        pool = [item(0, {'c0': 'UNKNOWN', 'c1': 'PASS'}, origins=['z']),
                item(0, {'c0': 'FAIL_ASSERT', 'c1': 'FAIL_ASSERT'}, origins=['a'])]
        result = s.select('task', pool, 1)
        chosen = result['selected'][0]
        self.assertEqual(chosen['construction_results'], {'c0': 'FAIL_ASSERT', 'c1': 'UNKNOWN'})
        self.assertEqual(chosen['origins'], ['a', 'z'])
        self.assertEqual(result['covered'], ['c0'])
        self.assertEqual(len(result['conflicts']['construction_label_conflicts']), 1)

    def test_target_and_unknown_field_rejection(self):
        for field in ['targets', 'evaluation', 'evaluation_results', 'method', 'metadata']:
            x = item(0); x[field] = []
            with self.subTest(field=field), self.assertRaises(ValueError):
                s.select('task', [x])

    def test_exact_k8_fallback_and_hash(self):
        result = s.select('task', [item(i) for i in range(12)])
        self.assertEqual(len(result['selected']), 8)
        self.assertEqual(result['budget_shortfall'], 0)
        ranks = [x['rank_sha256'] for x in result['steps']]
        self.assertEqual(ranks, sorted(ranks))
        self.assertFalse(result['uses_target_outcomes'])

    def test_nonfinite_nonjson_and_constructor_population_rejected(self):
        for value in [float('nan'), float('inf'), (1, 2)]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                s.canonical(value)
        x = item(0, {f'c{i}': 'PASS' for i in range(5)})
        with self.assertRaises(ValueError):
            s.select('task', [x])

    def test_dedup_expected_dictionary_order(self):
        pool = [item(0, expected={'a': 1, 'b': 2}), item(0, expected={'b': 2, 'a': 1})]
        self.assertEqual(s.select('task', pool)['admitted_count'], 1)


if __name__ == '__main__':
    unittest.main()
