"""Regenerate seven figures in a temporary working copy, without changing release data."""
import argparse
import gzip
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
EXPECTED = ['selection', 'confirmation', 'compression', 'exact_subset_attribution',
            'deployment_residual', 'deployment_compression', 'deployment_cost']


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, required=True,
                        help='New or empty directory; existing results are never overwritten.')
    args = parser.parse_args()
    output = args.output_dir.resolve()
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        parser.error('output-dir must be a new or empty directory')
    try:
        versions = {x: importlib.metadata.version(x) for x in ['numpy', 'matplotlib']}
    except importlib.metadata.PackageNotFoundError:
        parser.error('Install plotting dependencies: python3 -m pip install -r requirements-figures.txt')
    sys.dont_write_bytecode = True
    from verify import manifest_check
    manifest_check()
    compressed = json.loads((ROOT / 'provenance/COMPRESSED_INPUTS.json').read_text())
    with tempfile.TemporaryDirectory(prefix='aab-figures-') as temp:
        work = Path(temp) / 'analysis'
        shutil.copytree(ROOT / 'analysis', work, ignore=shutil.ignore_patterns('__pycache__'))
        for row in compressed:
            relative = Path(row['file']).relative_to('analysis')
            data = gzip.decompress((work / (str(relative) + '.gz')).read_bytes())
            assert hashlib.sha256(data).hexdigest() == row['uncompressed_sha256']
            (work / relative).write_bytes(data)
        env = dict(os.environ, MPLBACKEND='Agg', MPLCONFIGDIR=str(Path(temp) / 'mpl'),
                   PYTHONDONTWRITEBYTECODE='1')
        commands = ['generate_figures.py', 'plot_uniform_sampling.py', 'generate_appendix_figures.py']
        for script in commands:
            subprocess.run([sys.executable, script], cwd=work, env=env, check=True)
        files = [work / 'generated' / (name + suffix) for name in EXPECTED for suffix in ['.pdf', '.png']]
        assert all(p.is_file() and p.stat().st_size > 0 for p in files)
        output.mkdir(parents=True, exist_ok=True)
        for p in files:
            shutil.copy2(p, output / p.name)
        report = {'status': 'PASS', 'runtime': versions, 'figures': EXPECTED,
                  'output_files': [p.name for p in files], 'decompressed_inputs_hash_verified': True,
                  'target_executions': 0, 'model_calls': 0,
                  'scope': 'Regeneration from frozen exports; not a claim of pixel-identical historical rendering.'}
        (output / 'FIGURE_REPORT.json').write_text(json.dumps(report, indent=2) + '\n')
        print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
