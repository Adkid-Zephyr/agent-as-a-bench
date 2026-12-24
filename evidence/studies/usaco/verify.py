"""Recompute the two cohorts independently from archived per-submission/file verdicts."""
import subprocess
import sys
import tempfile
from pathlib import Path
from zipfile import ZipFile

for archive in ('USACO_replay.zip','USACO_third_replay.zip'):
    with tempfile.TemporaryDirectory() as folder, ZipFile(Path(__file__).with_name(archive)) as z:
        assert z.testzip() is None
        z.extractall(folder)
        subprocess.run([sys.executable,'replay.py'],cwd=folder,check=True)
