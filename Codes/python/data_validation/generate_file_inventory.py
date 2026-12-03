"""Generate the 11-column inventory for the 96 acoustic feature CSVs."""
from itertools import product
import pandas as pd
from common import args, files, load, sha256, save


def main():
    a = args(__doc__, 'file_inventory.csv')
    rows = []
    expected = set(product(
        ['fan', 'pump', 'slider', 'valve'],
        ['-6db', '0db', '6db'],
        ['id_00', 'id_02', 'id_04', 'id_06'],
        ['raw', 'lpf'],
    ))
    entries = files(a.root)
    seen = {config for _, config in entries}
    if seen != expected or len(entries) != 96:
        raise ValueError(f'Incomplete inventory. Missing: {sorted(expected - seen)}; unexpected: {sorted(seen - expected)}')
    entries.sort(key=lambda item: (item[1][0], int(item[1][1][:-2]), ['raw', 'lpf'].index(item[1][3]), item[1][2]))
    for p, (machine, snr, mid, processing) in entries:
        df = load(p)
        normal = int(df['label'].eq(1).sum())
        abnormal = int(df['label'].eq(0).sum())
        if normal + abnormal != len(df):
            raise ValueError(f'Invalid or missing labels in {p}')
        rows.append({
            'machine_type': machine.capitalize(),
            'snr_db': {'-6db': '-6db', '0db': '0db', '6db': '6db'}[snr],
            'preprocessing': processing,
            'machine_id': mid.upper(),
            'filename': p.name,
            'normal rows': normal,
            'abnormal_rows': abnormal,
            'total_rows': len(df),
            'missing_values': int(df.isna().sum().sum()),
            'duplicate_rows': int(df.duplicated().sum()),
            'sha256': sha256(p),
        })
    save(rows, a.output)
    report = pd.DataFrame(rows)
    print(f'Configurations: {len(report)}/96')
    print(report[['normal rows', 'abnormal_rows', 'total_rows', 'missing_values', 'duplicate_rows']].sum().to_string())


if __name__ == '__main__':
    main()
