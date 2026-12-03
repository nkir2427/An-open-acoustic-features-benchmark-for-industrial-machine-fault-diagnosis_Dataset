"""Example group split; use only after verifying candidate source identity provenance."""
from common import *
from sklearn.model_selection import GroupShuffleSplit
import argparse

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('root',type=Path); p.add_argument('--verified-source-linkage',action='store_true',required=True,help='Confirm independently verified filename correspondence across SNR variants'); p.add_argument('--output',type=Path,default=Path('split_manifest.csv')); a=p.parse_args()
    df=merged(a.root); keys=['source_recording_id','noise','processing']
    if df.duplicated(keys).any(): raise ValueError('Repeated variant keys')
    groups=df.source_recording_id
    train,test=next(GroupShuffleSplit(n_splits=1,test_size=.25,random_state=42).split(df,groups=groups))
    assert set(groups.iloc[train]).isdisjoint(groups.iloc[test])
    df['split']='train'; df.loc[test,'split']='test'
    for split,part in df.groupby('split'):
        print(split,len(part),part.label.value_counts().to_dict())
        if part.label.nunique()!=2: raise ValueError('Split lacks both classes')
    cols=['source_recording_id','machine','machine_id','noise','processing','filename','label','split']
    a.output.parent.mkdir(parents=True,exist_ok=True); df[cols].to_csv(a.output,index=False)
    print('GroupShuffleSplit is not stratified; inspect class counts. Never use identifier or label as predictor.')
if __name__=='__main__': main()
