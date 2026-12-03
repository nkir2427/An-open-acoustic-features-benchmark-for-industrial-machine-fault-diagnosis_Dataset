"""Load a compact feature CSV and separate predictors from labels."""
from common import load, FEATURES
import argparse
from pathlib import Path

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('csv',type=Path); a=p.parse_args()
    df=load(a.csv); X=df[FEATURES]; y=(df.label==0).astype(int)
    print('X:',X.shape,'anomaly-positive labels:',y.value_counts().to_dict())
if __name__=='__main__': main()
