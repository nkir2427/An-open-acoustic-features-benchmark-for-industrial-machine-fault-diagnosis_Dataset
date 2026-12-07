"""Shared helpers for the 96 compact feature CSVs (extract archives first)."""
from pathlib import Path
import re
import hashlib
import pandas as pd
import numpy as np

PATTERN = re.compile(r'^(fan|pump|slider|valve)_(-6dB|0dB|6dB)_(id_?(?:00|02|04|06))_(raw|lpf)\.csv$', re.I)
META = ['filename', 'duration']
META1 = ['label']
FEATURES = ['rms_mean','rms_std','zcr_mean','zcr_std','centroid_mean','centroid_std','bandwidth_mean','bandwidth_std','rolloff_mean','rolloff_std'] + [f'mfcc_mu_{i}' for i in range(1,14)] + [f'mfcc_var_{i}' for i in range(1,14)] + [f'logmel_mu_band_{i}' for i in range(1,65)] + [f'logmel_std_band_{i}' for i in range(1,65)]

def files(root):
    root = Path(root).resolve()
    found = []
    seen = set()
    for p in sorted(root.rglob('*.csv')):
        m = PATTERN.fullmatch(p.name)
        if not m:
            continue
        machine, snr, mid, processing = (x.lower() for x in m.groups())
        config = (machine, snr, 'id_'+mid[-2:], processing)
        if config in seen:
            raise ValueError(f'Duplicate configuration: {p}')
        seen.add(config)
        found.append((p, config))
    if not found:
        raise ValueError('No matching feature CSVs. Check naming convention and extracted directory.')
    return found

def load(p):
    df = pd.read_csv(p, dtype={'filename':'string'})
    if list(df.columns) != META + FEATURES + META1:
        raise ValueError(f'Unexpected schema/order in {p}; inspect header against common.FEATURES')
    return df

def sha256(p):
    h = hashlib.sha256()
    with open(p,'rb') as f:
        for chunk in iter(lambda: f.read(1024*1024), b''):
            h.update(chunk)
    return h.hexdigest()

def source_ids(df, config):
    machine, _, mid, _ = config
    if df.filename.isna().any() or df.filename.str.strip().eq('').any() or not df.label.isin([0,1]).all():
        raise ValueError('Invalid filename or label; cannot construct identifiers')
    # Candidate linkage only: original recording provenance must be verified independently.
    return machine+'_'+mid+'_'+df.label.astype(int).astype(str)+'_'+df.filename

def merged(root):
    parts=[]
    for p, config in files(root):
        df=load(p)
        df['source_recording_id']=source_ids(df,config)
        for key,val in zip(['machine','noise','machine_id','processing'],config):
            df[key]=val
        parts.append(df)
    return pd.concat(parts,ignore_index=True)

def args(description, output):
    import argparse
    p=argparse.ArgumentParser(description=description)
    p.add_argument('root',type=Path,help='Root of extracted feature archives')
    p.add_argument('--output',type=Path,default=Path(output))
    return p.parse_args()

def save(rows, path):
    path.parent.mkdir(parents=True,exist_ok=True)
    pd.DataFrame(rows).to_csv(path,index=False)
    print(f'Written {path}')
