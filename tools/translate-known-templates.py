"""Exact, hand-authored Hindi translations for matching known numeric templates.
Do not extrapolate unknown wording. Copy numbers, units, equations, option order unchanged.
"""
from pathlib import Path
import json,re
ROOT=Path(__file__).resolve().parents[1]
PAT=re.compile(r'A light horizontal beam pivots freely\. A (\d+) g known mass hangs (\d+) cm to the left; an unknown mass hangs (\d+) cm to the right\. The beam balances\. (Find the unknown mass\.|Find the moment of the known weight about the pivot \(g=10 m/s²\)\.|Find the distance of the unknown mass from the pivot in metres\.) Choose the value to 3 significant figures where needed\.')
TASKS={'Find the unknown mass.':'अज्ञात द्रव्यमान ज्ञात कीजिए।','Find the moment of the known weight about the pivot (g=10 m/s²).':'धुरी के सापेक्ष ज्ञात भार का बल आघूर्ण ज्ञात कीजिए (g=10 m/s²)।','Find the distance of the unknown mass from the pivot in metres.':'धुरी से अज्ञात द्रव्यमान की दूरी मीटर में ज्ञात कीजिए।'}
for_trans={}
for f in sorted((ROOT/'data/packs').glob('*/part-*.js')):
 _,qs=json.loads('['+re.search(r'window\.NEETRegisterChunk\((.*)\);\s*$',f.read_text(),re.S)[1]+']')
 for q in qs:
  m=PAT.fullmatch(q['text'])
  if not m:continue
  if q.get('visual') or q.get('examTrick') or q.get('wrongOptionExplanations') or q.get('shortTake')!='Use perpendicular lever arms measured from the pivot.':continue
  if not all(re.fullmatch(r'[0-9.eE+\-]+ (g|N m|m)',o) for o in q['options']):continue
  ex=re.fullmatch(r'(.+?)\. Evaluating the supplied quantities gives (.+)\.',q['explanation'])
  if not ex or ex[1]!=q['formula'] or ex[2]!=q['options'][q['answer']]:continue
  ws=q.get('workedSolution');
  if not isinstance(ws,list) or len(ws)!=2 or not ws[0].startswith('Apply: ') or not ws[1].startswith('Substitution and evaluation: '):continue
  a,b,c,ask=m.groups()
  for_trans[q['id']]={'text':f'एक हल्की क्षैतिज छड़ धुरी पर स्वतंत्र रूप से घूम सकती है। {a} g का ज्ञात द्रव्यमान बाईं ओर {b} cm की दूरी पर और अज्ञात द्रव्यमान दाईं ओर {c} cm की दूरी पर लटका है। छड़ संतुलन में है। {TASKS[ask]} जहाँ आवश्यक हो, तीन सार्थक अंकों तक मान चुनिए।','options':q['options'],'answer':q['answer'],'formula':q['formula'],'explanation':ex[1]+'। दिए गए मानों की गणना करने पर '+ex[2]+' प्राप्त होता है।','shortTake':'धुरी से मापी गई लंबवत बल भुजाओं का उपयोग करें।','workedSolution':['लागू सूत्र: '+ws[0].removeprefix('Apply: '),'मान रखने और गणना करने पर: '+ws[1].removeprefix('Substitution and evaluation: ')],'wrongOptionExplanations':[]}
base=ROOT/'data/i18n/hi';p=base/'part-002.json';p.write_text(json.dumps(for_trans,ensure_ascii=False,separators=(',',':')),encoding='utf-8');print('Translated matching records:',len(for_trans))
taxp=base/'taxonomy.json';t=json.loads(taxp.read_text());t.update({'Experimental Skills':'प्रायोगिक कौशल','Units and Measurements':'मात्रक और मापन','Experimental skills':'प्रायोगिक कौशल','Metre scale and moments':'मीटर स्केल और बल आघूर्ण','Mass by balance of moments':'बल आघूर्णों के संतुलन से द्रव्यमान'});taxp.write_text(json.dumps(t,ensure_ascii=False,indent=2),encoding='utf-8')
