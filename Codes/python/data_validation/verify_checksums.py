"""Verify a SHA-256 manifest against extracted files."""
from common import sha256, files
from pathlib import Path
import argparse
import re

def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('root',type=Path); ap.add_argument('manifest',type=Path); a=ap.parse_args()
    root=a.root.resolve(); failed=False; seen=set()
    for line in a.manifest.read_text(encoding='utf-8').splitlines():
        digest, rel=line.split('  ',1); p=(root/rel).resolve()
        if not p.is_relative_to(root) or not re.fullmatch(r'[0-9a-f]{64}',digest) or p in seen:
            raise ValueError(f'Invalid manifest entry: {line}')
        seen.add(p); ok=p.is_file() and sha256(p)==digest
        print('OK' if ok else 'FAIL',rel); failed |= not ok
    expected={p.resolve() for p,c in files(root)}
    if seen!=expected:
        print('Manifest coverage mismatch:',len(expected-seen),'unlisted;',len(seen-expected),'unexpected'); failed=True
    raise SystemExit(int(failed))
if __name__=='__main__': main()
