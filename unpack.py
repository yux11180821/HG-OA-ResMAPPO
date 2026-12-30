"""Verify and assemble the 20 HG-OA-ResMAPPO archives using Python 3.10+."""
import csv
import hashlib
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile

base = Path(__file__).resolve().parent
root = base / 'HG-OA-ResMAPPO'
if root.exists():
    sys.exit('Move the existing HG-OA-ResMAPPO directory before extracting.')
with (base / 'ARCHIVES.csv').open(encoding='utf-8',newline='') as stream:
    rows = list(csv.DictReader(stream))
if len(rows) != 20:
    sys.exit('Expected 20 archives.')
names = set()
for row in rows:
    archive = base / row['archive']
    if archive.parent != base or hashlib.sha256(archive.read_bytes()).hexdigest() != row['sha256']:
        sys.exit(f'Archive check failed for {archive.name}')
    with ZipFile(archive) as z:
        for entry in z.namelist():
            path = (base / entry).resolve()
            if root not in path.parents or path in names:
                sys.exit(f'Unexpected path {entry}')
            names.add(path)
if len(names) != 773:
    sys.exit(f'Expected 773 files, found {len(names)}.')
for row in rows:
    with ZipFile(base / row['archive']) as z:
        z.extractall(base)
subprocess.run([sys.executable, 'verify.py'],cwd=root,check=True)
