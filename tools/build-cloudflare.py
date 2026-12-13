"""Create Cloudflare Pages dist with only deployable assets. Legacy monolith is never copied."""
from pathlib import Path
import shutil,sys,json
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'dist';CAP=15_000_000
ROOT_FILES=['index.html','404.html','about.html','contact.html','editorial-policy.html','privacy-policy.html','study.html','terms.html','app.js','firebase-auth.js','home-bootstrap.js','medspore-icons.js','next-ui.js','practice-review.js','pwa.js','questions.js','revision.js','sw.js','styles.css','manifest.webmanifest','_headers','robots.txt','sitemap.xml','ads.txt']
DIRS=['assets','css','practice','subjects','hi','data/packs','data/catalogs','data/extensions','data/daily','data/i18n','data/json']
CONFIG=['config/site.js','config/push.js','data/bank-loader.js']
def main():
    files=set(ROOT_FILES+CONFIG)
    for name in DIRS:
        d=ROOT/name
        if d.is_dir():files.update(p.relative_to(ROOT).as_posix() for p in d.rglob('*') if p.is_file() and not p.is_symlink() and not p.name.startswith('.'))
    # Defense in depth: no legacy monolith or nested ZIP archive, no source/QA/private files.
    files={x for x in files if x!='data/questions.json' and not x.lower().endswith(('.zip','.bin','.cmd','.py','.md','.txt')) or x in ['robots.txt','ads.txt']}
    bad=[(x,(ROOT/x).stat().st_size) for x in files if (ROOT/x).is_file() and (ROOT/x).stat().st_size>CAP]
    missing=[x for x in files if not (ROOT/x).is_file()]
    if bad or missing or len(files)>20000:raise SystemExit('Deployment preflight failed: '+str({'oversize':bad,'missing':missing,'files':len(files)}))
    if OUT.exists():shutil.rmtree(OUT)
    for rel in sorted(files):
        p=OUT/rel;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/rel,p)
    print(json.dumps({'status':'PASS','output':'dist','files':len(files),'largestBytes':max((OUT/x).stat().st_size for x in files),'legacyMonolithExcluded':not (OUT/'data/questions.json').exists()}))
if __name__=='__main__':main()
