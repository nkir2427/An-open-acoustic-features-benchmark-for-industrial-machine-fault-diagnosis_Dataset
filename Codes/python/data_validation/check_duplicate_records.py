"""Count within-file duplicate rows, feature vectors and recording keys (excess rows)."""
from common import *

def main():
    a=args(__doc__,'duplicate_records_report.csv'); rows=[]; links=[]
    for p,c in files(a.root):
        df=load(p); ids=source_ids(df,c)
        rows.append(dict(file=p.relative_to(a.root.resolve()).as_posix(),rows=len(df),exact_duplicate_rows=int(df.duplicated().sum()),duplicate_feature_vectors=int(df[FEATURES].duplicated().sum()),duplicate_recording_keys=int(ids.duplicated().sum())))
        links.extend(dict(source_recording_id=i,noise=c[1],processing=c[3]) for i in ids)
    save(rows,a.output)
    l=pd.DataFrame(links)
    counts=l.groupby('source_recording_id').size().rename('rows')
    distinct=l.drop_duplicates().groupby('source_recording_id').size().rename('distinct_variants')
    report=pd.concat([counts,distinct],axis=1).reset_index()
    report['complete_six_variant_pattern']=(report.rows==6)&(report.distinct_variants==6)
    save(report,a.output.with_name('candidate_recording_coverage.csv'))
    print('Cross-variant matches are intentional candidate links, not evidence of shared source provenance.')
if __name__=='__main__': main()
