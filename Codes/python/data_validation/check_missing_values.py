"""Count missing cells, blank strings, nonnumeric cells and infinities separately."""
from common import *

def main():
    a=args(__doc__,'missing_values_report.csv'); rows=[]
    for p,c in files(a.root):
        df=load(p)
        blank=df.apply(lambda s: s.map(lambda v: isinstance(v,str) and not v.strip()))
        numeric=df[['duration','label']+FEATURES].apply(pd.to_numeric,errors='coerce')
        bad=numeric.isna() & ~df[numeric.columns].isna() & ~blank[numeric.columns]
        rows.append(dict(file=p.relative_to(a.root.resolve()).as_posix(),rows=len(df),missing_cells=int(df.isna().sum().sum()),blank_cells=int(blank.sum().sum()),nonnumeric_cells=int(bad.sum().sum()),infinite_cells=int(np.isinf(numeric.to_numpy(dtype=float)).sum()),invalid_labels=int((~df.label.isin([0,1])).sum())))
    save(rows,a.output)
if __name__=='__main__': main()
