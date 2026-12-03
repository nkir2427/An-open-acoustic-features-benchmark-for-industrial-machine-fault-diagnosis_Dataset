"""Write SHA-256 manifest for matching feature CSVs."""
from common import *

def main():
    a=args(__doc__,'checksums.sha256')
    a.output.parent.mkdir(parents=True,exist_ok=True)
    with a.output.open('w',encoding='utf-8',newline='\n') as f:
        for p,c in files(a.root):
            f.write(f'{sha256(p)}  {p.relative_to(a.root.resolve()).as_posix()}\n')
    print(f'Written {a.output}')
if __name__=='__main__': main()
