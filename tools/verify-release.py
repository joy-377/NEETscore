"""Fast structural checks for the complete site and optional comparison against a previous ZIP."""
from pathlib import Path
import hashlib,json,re,collections,urllib.parse,xml.etree.ElementTree as ET,zipfile,argparse,os
R=Path(__file__).resolve().parents[1];CAP=15_000_000
P=argparse.ArgumentParser();P.add_argument('--baseline',type=Path);a=P.parse_args();z=zipfile.ZipFile(a.baseline) if a.baseline else None
files={p.relative_to(R).as_posix():p for p in R.rglob('*') if p.is_file() and not any(x in ('dist','__pycache__','.git','node_modules') for x in p.relative_to(R).parts)}
assert 'data/questions.json' not in files
assert max(p.stat().st_size for p in files.values())<=CAP
assert len(files)<20000
assert all(not any(c in '<>:"|?*' for c in k) and all(not x.endswith((' ','.')) for x in k.split('/')) for k in files)
assert len({k.casefold() for k in files})==len(files)
qs={};parts=sorted(k for k in files if re.match(r'data/packs/[^/]+/part-.*\.js$',k))
for k in parts:
 raw=files[k].read_bytes()
 if z:assert raw==z.read(k),k
 _,records=json.loads('['+re.search(r'window\.NEETRegisterChunk\((.*)\);\s*$',raw.decode(),re.S)[1]+']')
 for q in records:assert q['id'] not in qs;qid=q['id'];qs[qid]=q
assert len(qs)==52439
manifest=json.loads(files['data/json/manifest.json'].read_text());export_ids=set()
for m in manifest['parts']:
 raw=files['data/json/'+m['file']].read_bytes();assert len(raw)==m['bytes'] and hashlib.sha256(raw).hexdigest()==m['sha256'] and len(raw)<=CAP;arr=json.loads(raw);assert len(arr)==m['count']
 for q in arr:assert q['id'] not in export_ids and q==qs[q['id']];export_ids.add(q['id'])
assert export_ids==set(qs)
reg=json.loads(files['production/static-registry.json'].read_text());assert len(reg)==1985
if z:assert files['production/static-registry.json'].read_bytes()==z.read('production/static-registry.json')
article=re.compile(r'<article\b([^>]*\bclass="card practice-question"[^>]*)>(.*?)</article>',re.S);ids=set();n=0
for path,group in reg.items():
 k='practice/'+path+'/index.html';s=files[k].read_text();found=article.findall(s);assert len(found)==len(group),(k,len(found),len(group));old=article.findall(z.read(k).decode()) if z else None
 for i,(attr,body) in enumerate(found):
  qid=re.search(r'\bid="([^"]+)"',attr)[1];key=int(re.search(r'data-answer="(\d+)"',attr)[1]);assert qid==group[i] and qid not in ids and key==qs[qid]['answer'],(k,qid);ids.add(qid);n+=1
  if old:assert body==old[i][1],('Question HTML content changed',qid)
assert n==52409
hi=json.loads(files['production/hindi-coverage.json'].read_text());translated={}
for k in files:
 if re.match(r'data/i18n/hi/part-\d+\.json$',k):
  for qid,q in json.loads(files[k].read_text()).items():assert qid not in translated and qid in qs and q.get('answer',qs[qid]['answer'])==qs[qid]['answer'];translated[qid]=q
assert len(translated)==hi['translatedRecords']
for path in hi['translatedPaths']:
 k='hi/practice/'+path+'/index.html';s=files[k].read_text();assert '<html lang="hi"' in s or 'lang="hi"' in s[:150]
 for qid in reg[path]:assert qid in translated and ('id="'+qid+'"') in s
 assert len(re.findall(r'data-answer="\d+"',s))==len(reg[path]);assert len(re.findall(r'hreflang="(?:en|hi|x-default)"',s))>=3
# All local href/src targets must exist; ignore external and fragment-only links.
refs=0;missing=[];attrs=re.compile(r'\b(?:href|src)\s*=\s*["\']([^"\']+)["\']',re.I)
htmls=[k for k in files if k.endswith('.html')]
for k in htmls:
 s=files[k].read_text();base=Path(k).parent
 for url in attrs.findall(s):
  u=urllib.parse.urlsplit(url)
  if u.scheme or u.netloc or not u.path or url.startswith('data:'):continue
  path=urllib.parse.unquote(u.path)
  target=os.path.normpath(path.lstrip('/') if path.startswith('/') else str(base/path)).replace('\\','/');refs+=1
  if target not in files and target.rstrip('/')+'/index.html' not in files:missing.append((k,url,target))
assert not missing,missing[:20]
ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9'};urls=[x.text for x in ET.parse(files['sitemap.xml']).findall('.//s:loc',ns)];assert len(urls)==len(set(urls))
for url in urls:
 u=urllib.parse.urlsplit(url);assert u.scheme=='https' and not u.query and not u.fragment
 path=u.path.lstrip('/');rel=path+'index.html' if u.path.endswith('/') else path+'.html';assert rel in files,(url,rel)
for k in ['index.html','app.js','revision.js','home-bootstrap.js','data/bank-loader.js','sw.js','next-ui.js']:
 assert 'data/questions.json' not in files[k].read_text(),k
report={'status':'PASS','sourceRecords':len(qs),'productionQuestions':n,'runtimeDemoCount':len(qs)-n,'unchangedQuestionPacks':len(parts) if z else None,'staticSets':len(reg),'englishPracticePages':sum(k.startswith('practice/') and k.endswith('/index.html') for k in files),'hindiRecords':len(translated),'hindiStaticSets':len(hi['translatedPaths']),'jsonParts':len(manifest['parts']),'largestJsonBytes':max(m['bytes'] for m in manifest['parts']),'sitemapUrls':len(urls),'localReferencesChecked':refs,'missingReferences':len(missing),'maxFileBytes':max(p.stat().st_size for p in files.values()),'filesInspected':len(files),'maxRelativePathLength':max(map(len,files))}
print(json.dumps(report,indent=2));(R/'production/NEXT-STRUCTURAL-QA.json').write_text(json.dumps(report,indent=2)+'\n')
if z:z.close()
