"""NEETScore data-only tools, Python 3.9+. No dependencies or internet."""
from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET,base64
SUBJECTS={'BIO11','BIO12','PHY11','PHY12','CHM11','CHM12'}
SLOTS=32
BASE=['DEMO']+[f'B{i:02d}' for i in range(1,16)]

def compact(x):return json.dumps(x,ensure_ascii=False,separators=(',',':')).replace('\u2028','\\u2028').replace('\u2029','\\u2029')
def digest(b):return hashlib.sha256(b).hexdigest()
def call_read(path,func):
 s=path.read_text(encoding='utf-8');m=re.search(r'window\.'+re.escape(func)+r'\((.*)\);\s*$',s,re.S)
 if not m:raise ValueError(f'Invalid data script: {path}')
 return json.loads('['+m.group(1)+']')
def visual_path(v):
 if not v or v in ('motion','circuit','benzene'):return None
 m=re.fullmatch(r'(?:asset:|assets/questions/)(IMG-[A-Z0-9-]+)(?:\.(svg|png|jpe?g|webp))?',v)
 if not m:raise ValueError('Invalid visual: '+str(v))
 return 'assets/questions/'+m[1]+'.'+(m[2] or 'svg')
def validate_visual(path,b):
 ext=Path(path).suffix.lower()
 if ext=='.svg':
  r=ET.fromstring(b);assert r.tag.endswith('svg'),path
  for e in r.iter():
   assert e.tag.split('}')[-1] not in ('script','foreignObject'),path
   for k,v in e.attrib.items():
    assert not k.split('}')[-1].lower().startswith('on'),path
    if k.split('}')[-1]=='href':assert v.startswith('#') or v.startswith('data:'),path
 elif ext=='.png':assert b.startswith(b'\x89PNG\r\n\x1a\n'),path
 elif ext in ('.jpg','.jpeg'):assert b.startswith(b'\xff\xd8\xff'),path
 elif ext=='.webp':assert b.startswith(b'RIFF') and b[8:12]==b'WEBP',path
 else:raise ValueError('Unsupported image type: '+path)

def validate_question(q,seen,expected_subject=None,demo=False):
 sid=q.get('subject');qid=q.get('id');assert sid in SUBJECTS and re.fullmatch('NEET-'+sid+r'-\d{6,}',qid or ''),qid
 assert not expected_subject or sid==expected_subject,qid
 assert (q.get('status')=='demo')==demo,qid
 assert qid not in seen,('Duplicate ID',qid)
 assert all(isinstance(q.get(k),str) and q[k].strip() for k in ('chapter','topic','micro','text','explanation')),qid
 assert q.get('difficulty') in ('Easy','Medium','Hard','Rank Booster'),qid
 o=q.get('options');assert isinstance(o,list) and len(o)==4 and all(isinstance(x,str) and x.strip() for x in o) and len(set(o))==4,qid
 a=q.get('answer');assert type(a)==int and 0<=a<4,qid
 for w in q.get('wrongOptionExplanations') or []:assert type(w['optionIndex'])==int and 0<=w['optionIndex']<4 and w['optionIndex']!=a and w['optionText']==o[w['optionIndex']] and w['explanation'],qid
 p=visual_path(q.get('visual'))
 if p and q.get('visualId'):assert q['visualId']==Path(p).stem,qid
 seen.add(qid);return p

def catalogs(root):
 lookup={}; slots={}
 for k in ['DEMO']+sorted(SUBJECTS):
  name,ms=call_read(root/'data/catalogs'/f'{k}.js','NEETRegisterCatalog');assert name==k
  for m in ms:assert m['subject']==k and m['id'] not in lookup;lookup[m['id']]=m
 assert set(lookup)==set(BASE)
 for i in range(1,SLOTS+1):
  k=f'slot-{i:03d}';name,ms=call_read(root/'data/extensions'/f'{k}.js','NEETRegisterCatalog');assert name==k and len(ms)<=1;slots[k]=ms
  for m in ms:assert m['id'] not in lookup and re.fullmatch(r'X[A-Z0-9_-]+',m['id']) and not m.get('demo');lookup[m['id']]=m
 return lookup,slots

def load(root,check_hash=True):
 lookup,slots=catalogs(root);seen=set();allq=[];refs=set();summary=[];base_d=hashlib.sha256()
 for key,m in lookup.items():
  total=0;info=json.loads((root/'data/packs'/key/'pack-info.json').read_text(encoding='utf-8'));hashes={f['path']:f['sha256'] for f in info['chunks']};assert info['count']==m['count']
  for f in m['chunks']:
   assert re.fullmatch('data/packs/'+re.escape(key)+r'/part-\d{3,5}\.js',f['path']) and f['key']==key+'/'+Path(f['path']).name
   p=root/f['path'];assert not check_hash or digest(p.read_bytes())==hashes[f['path']],str(p)
   k,qs=call_read(p,'NEETRegisterChunk');assert k==f['key'] and len(qs)==f['count'] and 1<=len(qs)<=500
   for q in qs:
    v=validate_question(q,seen,None if m.get('demo') else m['subject'],bool(m.get('demo')))
    if v:refs.add(v)
    allq.append(q)
   total+=len(qs)
  assert total==m['count'];summary.append({'pack':key,'count':total,'subject':m['subject']})
 for v in refs:assert (root/v).is_file(),('Missing visual',v);validate_visual(v,(root/v).read_bytes())
 # Base digest in original B01..B15 order, not catalogue order.
 by_pack={x:[] for x in BASE};
 for q in allq:
  if q.get('status')=='demo':by_pack['DEMO'].append(q)
  else:
   b=q.get('batch','');mm=re.search(r'-B(\d{2})$',str(b));
   if mm and 'B'+mm[1] in by_pack:by_pack['B'+mm[1]].append(q)
 # Strict hash of shipped base chunks, independent of extension installation.
 for key in BASE:
  for f in lookup[key]['chunks']:
   _,qs=call_read(root/f['path'],'NEETRegisterChunk')
   for q in qs:base_d.update(compact(q).encode());base_d.update(b'\n')
 original=json.loads((root/'production/BANK-INTEGRATION-MANIFEST.json').read_text())
 assert base_d.hexdigest()==original['questionRecordDigest'],'Base question data changed; restore original base packs'
 return allq,refs,summary,slots
