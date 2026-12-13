"""Draft Hindi translations of known source sentence templates, never guessed matches.
Every prose sentence must match an authored translation; formulas and values stay exact.
Existing Hindi records and original English sources remain unchanged.
"""
from pathlib import Path
import importlib.util, json, re, collections
ROOT=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('build_hindi', ROOT/'tools/build-hindi.py'); b=importlib.util.module_from_spec(s);s.loader.exec_module(b)
NUM=re.compile(r'[+−-]?(?:\d+(?:\.\d+)?|\.\d+)(?:[eE][+−-]?\d+)?')
def mapping(name):
    d={}
    for line in (ROOT/'tools'/name).read_text(encoding='utf-8').splitlines():
        if not line.strip():continue
        a,h=line.split('\t');assert a not in d or d[a]==h,a;d[a]=h
    return d
D=mapping('hindi-physics-sentences.tsv'); TAX=mapping('hindi-physics-taxonomy.tsv'); missing=collections.Counter()
def t(s):
    values=NUM.findall(s);key=NUM.sub('@',s)
    if key not in D:missing[key]+=1;raise KeyError(key)
    h=D[key];assert h.count('@')==len(values),(key,h)
    it=iter(values);return re.sub('@',lambda _:next(it),h)
def prose(s):return ' '.join(t(v) for v in re.split(r'(?<=[.?!])\s+(?=[A-Z])',s))
def trans(q):
    if q.get('visual') or q.get('visualDescription') or q.get('examTrick') or q.get('wrongOptionExplanations') or not q.get('formula') or q['micro'] not in TAX: return None
    if q.get('generationMethod')!='parameterised_numerical':return None
    # All options must be numeric values or symbolic unit strings. No unhandled prose.
    if not all(re.fullmatch(r'[+−-]?(?:\d+(?:\.\d+)?|\.\d+)(?:[eE][+−-]?\d+)?(?: [\wμΩ°%²³⁻¹⁴⁵⁶⁷⁸⁹⁰/·× -]+)?',o) for o in q['options']):return None
    if any(re.search(r'[A-Za-z]{3,}',o) and not re.fullmatch(r'[0-9.eE+−-]+ (?:min|rad|deg|kg m/s|rad/s|rad/s²|rev/s|mm²/min)',o) for o in q['options']):return None
    f=q['formula'];e=q['explanation'];ws=q.get('workedSolution') or []
    suffix=q['options'][q['answer']]
    if e!=f+'. Evaluating the supplied quantities gives '+suffix+'.' or len(ws)!=2 or ws[0]!='Apply: '+f or not ws[1].startswith('Substitution and evaluation: '):return None
    try:
        text=prose(q['text']);short=t(q['shortTake'])
    except KeyError:return None
    h={'text':text,'options':q['options'],'answer':q['answer'],'formula':f,'explanation':f+'। दिए गए मानों की गणना करने पर '+suffix+' प्राप्त होता है।','shortTake':short,'workedSolution':['लागू सूत्र: '+f,'मान रखने और गणना करने पर: '+ws[1].removeprefix('Substitution and evaluation: ')],'wrongOptionExplanations':[]}
    assert b.valid(q,h),q['id'];assert NUM.findall(q['text'])==NUM.findall(h['text']),q['id'];return h
base=ROOT/'data/i18n/hi';existing={}; new={}
for p in sorted(base.glob('part-*.json')):
    existing.update(json.loads(p.read_text(encoding='utf-8')))
for k,q in b.load_questions().items():
    if k in existing:continue
    h=trans(q)
    if h:new[k]=h
# Append only new translations. Never delete manually supplied translation parts.
part={};size=2;idx=max([int(p.stem.split('-')[-1]) for p in base.glob('part-*.json')],default=0)+1
for k,h in new.items():
    n=len(json.dumps({k:h},ensure_ascii=False,separators=(',',':')).encode())+1
    if size+n>14_500_000:
        (base/f'part-{idx:03d}.json').write_text(json.dumps(part,ensure_ascii=False,separators=(',',':')),encoding='utf-8');idx+=1;part={};size=2
    part[k]=h;size+=n
if part:(base/f'part-{idx:03d}.json').write_text(json.dumps(part,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
tax=base/'taxonomy.json';d=json.loads(tax.read_text(encoding='utf-8'));d.update(TAX);tax.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
print('Existing:',len(existing),'New:',len(new),'Total:',len(existing)+len(new));print('Unmatched phrases:',missing.most_common(30))
