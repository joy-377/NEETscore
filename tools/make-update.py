"""Produce an additive update ZIP. Never overwrite existing questions, assets or core code."""
import argparse,json,zipfile,base64,uuid,re,hashlib
from pathlib import Path
from banklib import *
p=argparse.ArgumentParser(description='Make a copy/paste NEETScore update ZIP from one subject JSON bank.');p.add_argument('input',type=Path);p.add_argument('output',type=Path);p.add_argument('--assets-dir',type=Path,help='Optional folder with new image files named IMG-*.svg/png/jpg/webp');a=p.parse_args();root=Path(__file__).resolve().parents[1]
qs0,refs,packs,slots=load(root);slot=next((k for k,v in slots.items() if not v),None)
if not slot:raise SystemExit('All 32 update slots are occupied. Request a slot expansion before adding more packs.')
d=json.loads(a.input.read_text(encoding='utf-8'));qs=d if isinstance(d,list) else d['questions'];assert qs,'No questions';sid=qs[0]['subject'];ids={q['id'] for q in qs0};new_refs=set();
for q in qs:
 v=validate_question(q,ids,sid,False)
 if v:new_refs.add(v)
# Existing referenced assets may be reused only without changing the original file.
assets={}; va=d.get('visualAssets',{}) if isinstance(d,dict) else {}
if isinstance(va,dict):
 for k,v in va.items():
  if not isinstance(v,str) or not v.startswith('data:image/') or ';base64,' not in v:raise ValueError('Invalid visual data')
  # A bare asset token denotes SVG; raster paths must carry an extension.
  path=visual_path(k);assets[path]=base64.b64decode(v.split(',',1)[1],validate=True)
else:
 for item in va:
  path=visual_path(item.get('path') or 'asset:'+item['visualId']);assets[path]=base64.b64decode(item['dataUri'].split(',',1)[1],validate=True)
files={};pack='X'+sid+'-'+uuid.uuid4().hex[:12].upper();assert not (root/'data/packs'/pack).exists();chunks=[]
for v in new_refs:
 existing=root/v; supplied=assets.get(v)
 if supplied is None and a.assets_dir and (a.assets_dir/Path(v).name).is_file():supplied=(a.assets_dir/Path(v).name).read_bytes()
 if existing.exists():
  if supplied is not None and existing.read_bytes()!=supplied:raise ValueError('Asset ID collision '+v)
 else:
  if supplied is None:raise ValueError('Missing new image '+v)
  validate_visual(v,supplied);files[v]=supplied
for i in range(0,len(qs),250):
 name=f'part-{i//250+1:03d}.js';key=pack+'/'+name;path='data/packs/'+key;b=('/* NEETScore additive update. */\nwindow.NEETRegisterChunk('+compact(key)+','+compact(qs[i:i+250])+');\n').encode();files[path]=b;chunks.append({'path':path,'key':key,'count':len(qs[i:i+250]),'sha256':digest(b)})
info={'pack':pack,'subject':sid,'count':len(qs),'draft':True,'chunks':chunks,'metadata':d.get('metadata',{}) if isinstance(d,dict) else {},'taxonomy':d.get('taxonomy',[]) if isinstance(d,dict) else [],'inputSHA256':digest(a.input.read_bytes()),'slot':slot};files[f'data/packs/{pack}/pack-info.json']=json.dumps(info,ensure_ascii=False,indent=2).encode()
man={'id':pack,'subject':sid,'count':len(qs),'demo':False,'chunks':[{k:f[k] for k in ('path','key','count')} for f in chunks]};files[f'data/extensions/{slot}.js']=('/* Authorized additive update. Do not reuse this slot. */\nwindow.NEETRegisterCatalog('+compact(slot)+','+compact([man])+');\n').encode()
files[f'production/updates/{pack}.txt']=(f'Pack {pack}: {len(qs)} questions; {slot}.\nBefore copying: check this slot is still empty on the exact destination website.\nCopy the CONTENTS of the update ZIP into the existing NEETScore folder. Overwrite only the reserved empty {slot}.js.\nDo not overwrite an occupied slot or any existing pack. Back up first. Refresh/reopen, check Content Manager, run verify-bank.py if Python is available.\nRollback: restore the original empty slot and remove the new pack directory. New question history remains local but inaccessible until the pack is restored.\nAcademic and image rights review is the publisher\'s responsibility.\n').encode()
with zipfile.ZipFile(a.output,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for f,b in files.items():z.writestr(f,b)
print('Created',a.output,'pack',pack,'slot',slot,'questions',len(qs),'new assets',sum(k.startswith('assets/') for k in files))
