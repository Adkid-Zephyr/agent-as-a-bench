"""Offline verification of release files and retained observations; no target execution."""
from pathlib import Path
import argparse
import gzip
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def manifest_check():
    manifest = json.loads((ROOT / 'MANIFEST.json').read_text())
    for row in manifest['files']:
        p = ROOT / row['file']
        assert p.is_file(), row['file']
        assert digest(p) == row['sha256'], row['file']
    return {'files': len(manifest['files']), 'status': 'PASS'}


def construction_check():
    root = ROOT / 'studies/construction/records'
    builds = sorted(root.glob('HumanEval-*/run-*'))
    assert len(builds) == 486
    accepted = 0
    targets = set()
    final_checks = 0
    for b in builds:
        methods = json.loads((b / 'frozen_methods.json').read_text())
        assert methods['sequences_sha256'] == digest(b / 'frozen_sequences.json')
        seq = json.loads((b / 'frozen_sequences.json').read_text())
        applications = json.loads((b / 'all_application_results.json').read_text())
        assert applications['task_id'] == methods['task_id']
        assert applications['repeat'] == methods['repeat']
        accepted += bool(methods['methods']['C']['accepted'])
        for name, app in applications['applications'].items():
            assert name in seq
            for target in app['artifacts']:
                targets.add(target['artifact_id'])
                for row in target['records']:
                    # Positions are one-based; no re-generation or re-scoring.
                    assert 1 <= row['slot'] <= max(32, len(seq[name]))
        final_checks += (b / 'C-validation-execution.json').is_file()
    assert accepted == 466
    assert len(targets) == 2584
    assert final_checks == 483
    return {'status': 'PASS', 'builds': len(builds), 'accepted_C': accepted,
            'unique_targets': len(targets), 'retained_C_final_checks': final_checks,
            'missing_final_checks_not_filled': 3}


def run_group(relative, commands):
    results = []
    with tempfile.TemporaryDirectory(prefix='aab-replay-') as temporary:
        work = Path(temporary) / 'work'
        shutil.copytree(ROOT / relative, work, ignore=shutil.ignore_patterns('__pycache__'))
        for p in work.rglob('*.json.gz'):
            p.with_suffix('').write_bytes(gzip.decompress(p.read_bytes()))
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
        for command in commands:
            result = subprocess.run([sys.executable] + command, cwd=work, env=env,
                                    text=True, capture_output=True, timeout=120)
            if result.returncode:
                raise RuntimeError(relative + '/' + command[0] + '\n' +
                                   result.stdout[-3000:] + result.stderr[-3000:])
            results.append({'command': command, 'status': 'PASS',
                            'stdout': result.stdout.strip(), 'stderr': result.stderr.strip()})
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--group', choices=['all', 'analysis', 'repetition', 'depth', 'prospective', 'construction', 'rebuttal', 'usaco'], default='all')
    args = parser.parse_args()
    result = {'manifest': manifest_check()}
    groups = {'usaco': ('studies/usaco', [['verify.py']]), 'rebuttal': ('rebuttal', [['verify.py']]), 'analysis': ('analysis', [
        ['verify_numbers.py'], ['verify_intervals.py'],
        ['verify_followups.py', '--check-tables'], ['verify_format_sensitivity.py'],
        ['verify_rebuttal_six_targets.py']]),
    'repetition': ('studies/repetition', [
        ['recompute.py', 'EVALUATION_TABLE.json', 'local-result.json'],
        ['test_recompute.py'], ['verify_matrix.py']]),
    'depth': ('studies/depth', [
        ['recompute.py', 'local-result.json'], ['test_recompute.py'],
        ['test_selector.py'], ['replay_compact_selection.py'], ['verify_compact.py']]),
    'prospective': ('studies/prospective', [['replay.py']])}
    for name, (path, commands) in groups.items():
        if args.group in ('all', name):
            result[name] = run_group(path, commands)
    if args.group in ('all', 'construction'):
        result['construction'] = construction_check()
    result.update(status='PASS', network_requests=0, model_calls=0, target_executions=0,
                  scope='Numerical and recorded-observation replay, not independent semantic certification.')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
