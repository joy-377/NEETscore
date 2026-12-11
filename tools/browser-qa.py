"""Embedded browser functional test. Actual JS/CSS/asset bytes, simulated navigation/storage due to browser sandbox."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import re,json,base64,mimetypes,time
from collections import Counter
root=Path(__file__).resolve().parents[1];out=root/'qa-screenshots';out.mkdir(exist_ok=True);logs=[]
def log(x):print(x,flush=True);logs.append(x)
def check(x,msg):assert x,msg;log('PASS '+msg)
def uri(name):
 p=(root/name).resolve();assert p.is_relative_to(root) and p.is_file(),name
 return 'data:'+(mimetypes.guess_type(p.name)[0] or 'application/octet-stream')+';base64,'+base64.b64encode(p.read_bytes()).decode()
def css(name):
 f=root/name;s=f.read_text();s=re.sub(r'@import\s+url\(([^)]+)\);',lambda m:css(str((f.parent/m[1].strip('\"\'')).resolve().relative_to(root))),s)
 def cv(m):
  p=(f.parent/m[1].strip('\"\'')).resolve();return 'url('+uri(str(p.relative_to(root)))+')' if p.is_relative_to(root) and p.is_file() else m[0]
 return re.sub(r'url\(([^)]+)\)',cv,s)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);c=b.new_context(viewport={'width':1440,'height':1000},accept_downloads=True);pg=c.new_page();pg.set_default_timeout(18000);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('dialog',lambda d:d.accept('QA reviewer') if d.type=='prompt' else d.accept());t=time.time()
 h=(root/'index.html').read_text();scripts=re.findall(r'<script src="([^"]+)"></script>',h);h=re.sub(r'<script src="[^"]+"></script>','',h);h=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+css(m[1])+'</style>',h);h=re.sub(r'<link rel="(?:icon|manifest)"[^>]*>','',h);h=h.replace('src="assets/favicon.svg"','src="'+uri('assets/favicon.svg')+'"');pg.set_content(h,wait_until='domcontentloaded')
 def read(name):
  f=(root/name).resolve();assert f.is_relative_to(root) and f.is_file() and f.suffix=='.js',name;return f.read_text(encoding='utf-8')
 pg.expose_function('__readExactScript',read);pg.expose_function('__readExactAsset',uri)
 pg.evaluate('''()=>{let store={};Object.defineProperty(window,'localStorage',{value:{getItem:k=>store[k]??null,setItem:(k,v)=>store[k]=String(v),removeItem:k=>delete store[k]}});window.__testStore=store;const append=document.head.append.bind(document.head);document.head.append=(...els)=>{for(const el of els){if(el?.tagName==='SCRIPT'&&el.getAttribute('src')){const name=el.getAttribute('src');__readExactScript(name).then(code=>{(0,eval)(code+'\\n//# sourceURL='+name);el.onload?.()}).catch(err=>{console.error('Script read failed',name,String(err));el.onerror?.()})}else append(el)}};const watch=()=>{for(const el of document.querySelectorAll('img[src^="assets/"]')){if(el.dataset.qaLoading)continue;el.dataset.qaLoading='1';const name=el.getAttribute('src');el.removeAttribute('srcset');__readExactAsset(name).then(uri=>{el.src=uri})}};new MutationObserver(watch).observe(document.documentElement,{subtree:true,childList:true});watch();}''')
 for name in scripts:pg.evaluate('(s)=>(0,eval)(s)',read(name))
 pg.wait_for_selector('#app .v26-greeting',timeout=150000);log('Embedded Chromium boot in '+str(round(time.time()-t,1))+' s (test harness, not normal load time)')
 def act(a,v=None):pg.locator(f'button[data-act="{a}"]'+(f'[data-val={json.dumps(str(v))}]' if v is not None else '')).first.click()
 def nav(s):
  loc=pg.locator(f'button[data-page="{s}"]:visible')
  if loc.count():loc.first.click()
  else:pg.locator('#menu').click();pg.locator(f'button[data-page="{s}"]:visible').first.click()
 def body():return pg.locator('#app').inner_text()
 def shot(n):pg.screenshot(path=str(out/(n+'.png')),full_page=False)
 def fit():return pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
 def find(qid):nav('Search');pg.locator('#search').fill(qid);pg.locator(f'[data-act=single][data-val="{qid}"]').wait_for();act('single',qid);check(qid in body(),'Question reachable '+qid)
 def answer(qid,correct=True):
  a=pg.evaluate('(id)=>NEET_QUESTIONS.find(q=>q.id===id).answer',qid);act('answer',str(a if correct else (a+1)%4));act('check')
 def image():
  pg.locator('img.academic-visual').wait_for();pg.wait_for_function('document.querySelector("img.academic-visual")?.naturalWidth>0',timeout=12000);check(pg.locator('img.academic-visual').evaluate('(e)=>e.complete&&e.naturalWidth>0'),'Actual diagram renders')
 check(pg.evaluate('NEET_QUESTIONS.length')==50030,'50,030 runtime records');check(pg.evaluate('NEET_BANK_META.productionDraftCount')==50000,'50,000 production records');check(pg.evaluate('NEET_BANK_META.warnings.length')==0,'No loader warnings');check(pg.evaluate('new Set(NEET_QUESTIONS.map(q=>q.id)).size')==50030,'Unique IDs');check(pg.evaluate('NEET_BANK_META.visualProductionCount')==2803,'2,803 visual production records')
 for sid,count in [('BIO11',13705),('BIO12',11305),('PHY11',6255),('PHY12',6255),('CHM11',6005),('CHM12',6505)]:check(pg.evaluate('(s)=>NEET_QUESTIONS.filter(q=>q.subject===s).length',sid)==count,sid+' count')
 for w in [320,390,834,1440]:
  pg.set_viewport_size({'width':w,'height':1000});check(fit(),f'Home fits {w}px')
  if w in [390,1440]:shot('home'+str(w))
 check(pg.locator('.neet-subject').count()==6,'Six compact subject cards');act('subject','BIO12');check('Biotechnology' in body(),'Biology 12 chapters');act('chapter','Biotechnology: Principles and Processes');act('topic',pg.locator('[data-act=topic]').first.get_attribute('data-val'));act('subtopic',pg.locator('[data-act=subtopic]').first.get_attribute('data-val'));act('micro',pg.locator('[data-act=micro]').first.get_attribute('data-val'));check('Practice' in body(),'Chapter to micro-topic navigation');act('start','Browse');check(pg.locator('.option').count()==4,'Micro-topic practice');act('exit')
 for qid in ['NEET-BIO11-003430','NEET-BIO11-006855','NEET-BIO11-010280','NEET-BIO11-013705','NEET-BIO12-003755','NEET-BIO12-007505','NEET-BIO12-011305','NEET-PHY11-003130','NEET-PHY11-006255','NEET-PHY12-003130','NEET-PHY12-006255','NEET-CHM11-003005','NEET-CHM11-006005','NEET-CHM12-003255','NEET-CHM12-006505']:
  find(qid);check(pg.locator('.option').count()==4,'Four options '+qid);act('exit')
 find('NEET-BIO11-000006');answer('NEET-BIO11-000006');check(pg.locator('.wrong-detail').count()==3,'Biology full distractor text');check('Short take' in body(),'Biology takeaway');act('finish');check('4 / 4 marks' in body(),'Correct +4 scoring')
 for sid in ['PHY11','PHY12','CHM11','CHM12']:
  qid=pg.evaluate('(s)=>NEET_QUESTIONS.find(q=>q.subject===s&&q.visual?.startsWith("asset:")&&q.status!=="demo").id',sid);find(qid);image();answer(qid);check('Short take' in body(),sid+' explanation');shot('visual-'+sid);act('finish');check('4 / 4 marks' in body(),sid+' scoring')
 qid=pg.evaluate('NEET_QUESTIONS.find(q=>q.subject==="PHY12"&&q.formula&&q.batch==="PHY12-B11").id');find(qid);answer(qid,False);check('Formula used' in body() and 'Worked solution' in body() and pg.locator('.wrong-detail').count()==0,'Numerical formula & solution');act('bookmark',qid);act('finish');check('-1 / 4 marks' in body(),'Incorrect -1 scoring')
 nav('Custom');act('treeclear');act('treeexpand',pg.locator('[data-act=treeexpand]').first.get_attribute('data-val'));check(pg.locator('[data-act=treeexpand]').count()>6,'Expandable custom tree');act('treeall');pg.locator('select[data-config=format]').select_option(label='Visual');check('matching MCQs' in body(),'Visual filter count');
 for w in [390,834,1440]:
  pg.set_viewport_size({'width':w,'height':1000});check(fit(),f'Custom fits {w}px')
  if w!=834:shot('custom'+str(w))
 act('start','Custom');act('exit');nav('Daily');check('1 / 10' in body(),'Daily 10 questions');act('answer','0');act('check');act('day','1');act('day','2');act('day','3');check('1 / 10' in body(),'Four date tabs');act('day','0');check(pg.locator('.feedback').count()==1,'Daily response restored');act('exit')
 nav('Test');act('exam','Full NEET Mock');check('180' in body() and '720' in body(),'Full mock configuration');act('start','Test');check(pg.locator('#countdown').count()==1 and '1 / 180' in body(),'Timed full mock');sess=pg.evaluate('JSON.parse(localStorage.getItem("neetscore-medspore-v05-test")).active');check(Counter(x.split('-')[1][:3] for x in sess['ids'])=={'BIO':90,'PHY':45,'CHM':45},'90/45/45 blueprint');act('answer','0');act('exit');act('resume');check('1 / 180' in body() and pg.locator('.option.selected').count()==1,'Session resume');act('finish');check('720 marks' in body(),'Full mock result');shot('fullmock-result')
 nav('Insight');act('insub','BIO11');act('inschapter','The Living World');check('Completion' in body() and 'Accuracy' in body(),'Chapter-wise insight');shot('insight-chapter');nav('Profile');check('Sign in with Google (not configured)' in body(),'Sign-in placeholder');nav('Content');check('50,000' in body() and 'B15' in body() and '32 unused update slots' in body(),'Pack status');nav('Search');pg.locator('#search').fill('biology');pg.wait_for_timeout(350);check(pg.locator('[data-act=single]').count()<=60,'Search pagination');nav('Settings');act('toggle','dark');check(pg.evaluate('document.documentElement.dataset.theme')=='dark','Dark theme');nav('Flashcards');act('flashflip');check('Show question' in body(),'Flashcards');nav('Settings');
 with pg.expect_download() as dl:pg.locator('[data-act=export]').first.click()
 path=out/'qa-export.json';dl.value.save_as(str(path));v=json.loads(path.read_text());check(v['schema']=='neetscore-progress-v1' and len(v['data']['attempts'])>0,'Progress backup exports');path.unlink();check(not errs,'No uncaught JS errors: '+repr(errs));b.close()
(root/'browser-test-log.txt').write_text('\n'.join(logs)+'\n',encoding='utf-8')
