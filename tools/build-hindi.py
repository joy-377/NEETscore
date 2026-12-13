"""Create independently addressable, crawlable Hindi pages ONLY for complete translation sets.
Inputs: data/i18n/hi/part-*.json (ID -> translated fields). Python 3 + beautifulsoup4.
No translation is invented and no original question or answer index is changed.
"""
from pathlib import Path
import json,re,os,html,urllib.parse,collections
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parents[1]
CAP=15_000_000

def load_questions():
    out={}
    for p in sorted((ROOT/'data/packs').glob('*/part-*.js')):
        _,qs=json.loads('['+re.search(r'window\.NEETRegisterChunk\((.*)\);\s*$',p.read_text(encoding='utf-8'),re.S)[1]+']')
        for q in qs:out[q['id']]=q
    return out

def valid(q,h):
    if not all(isinstance(h.get(k),str) and h[k].strip() for k in ('text','explanation')):return False
    if not isinstance(h.get('options'),list) or len(h['options'])!=4 or len(set(h['options']))!=4 or not all(isinstance(x,str) and x.strip() for x in h['options']):return False
    if 'answer' in h and h['answer']!=q['answer']:return False
    if any(q.get(k) and not h.get(k) for k in ('shortTake','workedSolution','examTrick','visualDescription')):return False
    if q.get('formula') and 'formula' in h and h['formula']!=q['formula']:return False
    old=q.get('wrongOptionExplanations') or [];new=h.get('wrongOptionExplanations') or []
    if len(old)!=len(new):return False
    for w in new:
        i=w.get('optionIndex');
        if type(i)!=int or i not in [x['optionIndex'] for x in old] or not w.get('explanation') or w.get('optionText')!=h['options'][i]:return False
    if len({w['optionIndex'] for w in new})!=len(new):return False
    # Require actual Devanagari in the prose, not English marked as Hindi.
    return bool(re.search('[\u0900-\u097f]',h['text'])) and bool(re.search('[\u0900-\u097f]',h['explanation']))

# Human-readable translations for navigation and the already translated growth set.
UI={'Home':'होम','Daily':'दैनिक','Custom':'कस्टम','Test':'टेस्ट','Insight':'प्रगति','Question Bank':'प्रश्न बैंक','Explore NeetSakha →':'NeetSakha देखें →','Explore & Practice':'खोजें और अभ्यास करें','Continue Learning':'अध्ययन जारी रखें','Question palette':'प्रश्न सूची','Find question':'प्रश्न खोजें','Find':'खोजें','Read all':'सभी पढ़ें','Share':'साझा करें','Previous':'पिछला','Next':'अगला','Skip':'छोड़ें','Finish':'समाप्त करें','Close ×':'बंद करें ×','☆ Save':'☆ सहेजें','Saved Library':'सहेजे गए प्रश्न','Smart Revision':'स्मार्ट रिवीजन','Daily Dose':'दैनिक प्रश्न','Mock Tests':'मॉक टेस्ट','Custom QBank':'कस्टम प्रश्न बैंक','All Subjects':'सभी विषय','Explore →':'देखें →','Explore full subtopic →':'पूरा उपविषय देखें →','Profile':'प्रोफ़ाइल','Settings':'सेटिंग्स','Flashcards':'फ्लैशकार्ड','Study Notes':'अध्ययन नोट्स','Study Articles':'अध्ययन लेख','Search':'खोज','Test History':'टेस्ट इतिहास','Mistake Vault':'गलत प्रश्न','About':'हमारे बारे में','Privacy Policy':'गोपनीयता नीति','Terms and Conditions':'नियम और शर्तें','Easy':'आसान','Medium':'मध्यम','Hard':'कठिन','Rank Booster':'रैंक बूस्टर','BIO11':'जीव विज्ञान · कक्षा 11','Diversity in Living World':'जीव जगत में विविधता','The Living World':'जीव जगत','What is living?':'जीवित क्या है?','Growth and reproduction':'वृद्धि और प्रजनन','Growth and Reproduction':'वृद्धि और प्रजनन','Why other options are incorrect':'अन्य विकल्प गलत क्यों हैं','Short take':'संक्षिप्त सार','Worked solution':'विस्तृत हल','Exam trick':'परीक्षा सूत्र','Formula':'सूत्र'}

def settext(node,text):
    if node:node.clear();node.append(text)

def translate_page(src,dest,ids,hq,qs,taxonomy):
    raw=re.sub(r'<!-- NEET-SEO-BEGIN -->.*?<!-- NEET-SEO-END -->','',src.read_text(encoding='utf-8'),flags=re.S);soup=BeautifulSoup(raw,'lxml' if __import__('importlib').util.find_spec('lxml') else 'html.parser')
    for a in soup.select('.sakha-lang-alternate'):a.decompose()
    soup.body.attrs.pop('data-lang-alt',None)
    soup.html['lang']='hi';soup.body['data-content-language']='hi'
    for tag in soup.find_all(['a','link','img','script']):
        for a in ('href','src'):
            u=tag.get(a)
            if not u or u.startswith(('#','/','http:','https:','mailto:','data:')):continue
            parsed=urllib.parse.urlsplit(u);target=os.path.normpath(src.parent/parsed.path) if parsed.path else src
            new=os.path.relpath(target,dest.parent).replace(os.sep,'/')
            tag[a]=urllib.parse.urlunsplit(('', '',new,parsed.query,parsed.fragment))
    soup.body['data-root']=os.path.relpath(ROOT,dest.parent).replace(os.sep,'/')+'/'
    for node in soup.find_all(string=True):
        raw=str(node);t=raw.strip()
        if t in UI or t in taxonomy:node.replace_with(raw.replace(t,taxonomy.get(t,UI.get(t,t))))
        elif re.fullmatch(r'\d+ MCQs(?: →)?',t):node.replace_with(raw.replace('MCQs','प्रश्न'))
    name=qs[ids[0]]['micro'];localized=taxonomy.get(name,UI.get(name))
    if not localized:raise ValueError('Missing Hindi micro-topic label: '+name)
    settext(soup.title,localized+' | NeetSakha');settext(soup.select_one('main h1'),localized)
    for old_desc in soup.select('meta[name=description]'):old_desc.decompose()
    desc=soup.new_tag('meta',attrs={'name':'description','content':localized+' — NEET UG के '+str(len(ids))+' बहुविकल्पीय प्रश्न, उत्तर और व्याख्या।'});soup.head.append(desc)
    for c in soup.select('.practice-question'):
        q=qs[c['id']];h=hq[c['id']];c['lang']='hi'
        settext(c.select_one('h2.question-stem'),h['text'])
        for b in c.select('[data-option]'):settext(b.select_one('span:last-child'),h['options'][int(b['data-option'])])
        a=c.select_one('.practice-answer');a.clear();i=q['answer']
        p=soup.new_tag('p');strong=soup.new_tag('strong');strong.string='सही उत्तर: '+chr(65+i)+'. '+h['options'][i];p.append(strong);a.append(p)
        p=soup.new_tag('p');p.string=h['explanation'];a.append(p)
        for k,label in [('formula','सूत्र'),('workedSolution','विस्तृत हल'),('shortTake','संक्षिप्त सार'),('examTrick','परीक्षा सूत्र')]:
            val=h.get(k) or (q.get(k) if k=='formula' else None)
            if val:
                head=soup.new_tag('h3');head.string=label;a.append(head)
                for v in val if isinstance(val,list) else [val]:p=soup.new_tag('p');p.string=v;a.append(p)
        if h.get('wrongOptionExplanations'):
            head=soup.new_tag('h3');head.string='अन्य विकल्प गलत क्यों हैं';a.append(head)
            for w in h['wrongOptionExplanations']:
                p=soup.new_tag('p');b=soup.new_tag('b');b.string=chr(65+w['optionIndex'])+'. '+w['optionText'];p.append(b);p.append(' — '+w['explanation']);a.append(p)
        if q.get('referenceSection'):
            p=soup.new_tag('p',attrs={'class':'small'});p.string='स्रोत: '+q['referenceSection'];a.append(p)
        image=c.select_one('.practice-image')
        if image and h.get('visualDescription'):image['alt']=h['visualDescription']
    find=soup.select_one('#findInput')
    if find:find['placeholder']='प्रश्न संख्या, ID या पाठ'
    dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(str(soup),encoding='utf-8')

def build():
    qs=load_questions(); registry=json.loads((ROOT/'production/static-registry.json').read_text());base=ROOT/'data/i18n/hi';base.mkdir(exist_ok=True)
    if not list(base.glob('part-*.json')):
        sample=json.loads((ROOT/'data/i18n/hi-sample.js').read_text().split('window.SAKHA_HI=',1)[1].rstrip().removesuffix(';'))
        for k,v in sample.items():v['answer']=qs[k]['answer']
        (base/'part-001.json').write_text(json.dumps(sample,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
    hq={};mapping={};files=[]
    for p in sorted(base.glob('part-*.json')):
        if p.stat().st_size>CAP:raise ValueError('Oversize Hindi part '+str(p))
        d=json.loads(p.read_text(encoding='utf-8'));part={}
        for k,h in d.items():
            if k not in qs or k in hq or not valid(qs[k],h):raise ValueError('Invalid or duplicate translation: '+k)
            # Never permit a translation overlay to override question identity, answer index, subject, status or other metadata.
            h={key:h[key] for key in ['text','options','explanation','shortTake','wrongOptionExplanations','formula','workedSolution','examTrick','visualDescription'] if key in h}
            hq[k]=h;part[k]=h;mapping[k]=p.stem+'.js'
        js='window.SAKHA_HI=Object.assign(window.SAKHA_HI||{},'+json.dumps(part,ensure_ascii=False,separators=(',',':'))+');\n'
        if len(js.encode())>CAP:raise ValueError('Hindi JS part over cap; split '+p.name)
        p.with_suffix('.js').write_text(js,encoding='utf-8');files.append(p.stem+'.js')
    (base/'index.js').write_text('window.SAKHA_HI_INDEX='+json.dumps(mapping,separators=(',',':'))+';\n',encoding='utf-8')
    taxpath=base/'taxonomy.json'
    if not taxpath.exists():
        labels={}
        # Labels for the existing fully translated sample; do not invent labels for unknown future sets.
        for k,q in qs.items():
            if k in hq:
                for f in ('unit','chapter','topic','subtopic','micro'):
                    val=q[f]; print(f,val) if not labels and f=='unit' else None
                    if val in UI:labels[val]=UI[val]
                    elif 'growth' in val.lower() and 'reproduction' in val.lower():labels[val]='वृद्धि और प्रजनन'
                    elif 'growth' in val.lower():labels[val]='वृद्धि'
        taxpath.write_text(json.dumps(labels,ensure_ascii=False,indent=2),encoding='utf-8')
    taxonomy=json.loads(taxpath.read_text(encoding='utf-8'))
    complete={k:ids for k,ids in registry.items() if all(i in hq for i in ids) and (qs[ids[0]]['micro'] in taxonomy or qs[ids[0]]['micro'] in UI)}
    for k,ids in complete.items():translate_page(ROOT/'practice'/k/'index.html',ROOT/'hi/practice'/k/'index.html',ids,hq,qs,taxonomy)
    report={'translatedRecords':len(hq),'productionRecords':sum(len(ids) for ids in registry.values()),'completeSets':len(complete),'translatedPaths':list(complete),'translationParts':files,'status':'Draft translations; independent subject expert review pending'}
    (ROOT/'production/hindi-coverage.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(report,ensure_ascii=False))
if __name__=='__main__':build()
