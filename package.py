"""Fabrique deux archives de livraison ; le paquet web isole PHP et les fichiers privés."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import argparse, sys
from build import ROOT,build
from verify import verify
def add_dir(z,src,prefix,private=False):
    for f in sorted(src.rglob('*')):
        r=f.relative_to(src)
        if f.is_file() and all(not x.startswith('.') and x not in ('__pycache__','state') for x in r.parts) and f.suffix!='.pyc' and not (private and f.name=='config.php'):
            z.write(f,prefix+'/'+r.as_posix())
def packages(dest,public):
    build(public);verify(ROOT/'dist')
    dest.mkdir(parents=True,exist_ok=True)
    with ZipFile(dest/'Altigram-V1-Hostinger.zip','w',ZIP_DEFLATED) as z:
        add_dir(z,ROOT/'dist','public_html')
        z.write(ROOT/'hostinger/contact.php','public_html/contact.php')
        add_dir(z,ROOT/'private','altigram-private',True)
        z.write(ROOT/'docs/Guide-Altigram.md','Guide-Altigram.md')
    with ZipFile(dest/'Altigram-V1-Sources.zip','w',ZIP_DEFLATED) as z:
        for folder in ('src','assets','content','docs','hostinger','private'):
            add_dir(z,ROOT/folder,'altigram/'+folder,folder=='private')
        for name in ('build.py','verify.py','package.py','.gitignore'):
            z.write(ROOT/name,'altigram/'+name)
        z.write(ROOT/'docs/Guide-Altigram.md','altigram/LISEZ-MOI.md')
    for f in sorted(dest.glob('Altigram-V1-*.zip')):
        with ZipFile(f) as z:assert z.testzip() is None
        print(f'{f.name} · {f.stat().st_size:,} octets')
if __name__=='__main__':
    args=argparse.ArgumentParser();args.add_argument('--production',action='store_true');args.add_argument('--out',type=Path,default=ROOT.parent/'Altigram-Livraison');o=args.parse_args();packages(o.out,o.production)
