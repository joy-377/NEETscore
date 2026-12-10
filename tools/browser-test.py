from pathlib import Path
from playwright.sync_api import sync_playwright
import json, time, sys
site=Path(__file__).resolve().parents[1]; out=site/'qa-screenshots';out.mkdir(exist_ok=True)
logs=[]
def log(s): print(s,flush=True);logs.append(s)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 c=b.new_context(viewport={'width':1440,'height':1000},accept_downloads=True);pg=c.new_page();pg.set_default_timeout(12000);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('dialog',lambda d:d.accept())
 url=(site/'index.html').as_uri();method='direct file URL'
 try:
  pg.goto(url,wait_until='load',timeout=20000);pg.wait_for_selector('#app h1',timeout=5000)
 except Exception as e:
  log('Direct file navigation unavailable: '+str(e).splitlines()[0]);method='inlined HTML + actual scripts/styles (simulated storage)'
  import re,base64,mimetypes
  h=(site/'index.html').read_text()
  def data(path):
   f=site/path
   if not f.is_file():return path
   return 'data:'+(mimetypes.guess_type(f.name)[0] or 'application/octet-stream')+';base64,'+base64.b64encode(f.read_bytes()).decode()
  def css(m):
   f=site/m[1];t=f.read_text()
   t=re.sub(r"@import\s+url\(([^)]+)\);",lambda z:(f.parent/z[1].strip(chr(39)+chr(34))).read_text() if (f.parent/z[1].strip(chr(39)+chr(34))).is_file() else z[0],t)
   t=re.sub(r"url\(([^)]+)\)",lambda z:"url("+data(str((f.parent/z[1].strip(chr(39)+chr(34))).resolve().relative_to(site)))+")" if "../assets/" in z[1] else z[0],t)
   return '<style>'+t+'</style>'
  h=re.sub(r'<link rel="stylesheet" href="([^"]+)">',css,h)
  h=re.sub(r'<link rel="(?:icon|manifest)"[^>]*>','',h)
  h=h.replace('src="assets/favicon.svg"','src="'+data('assets/favicon.svg')+'"')
  h=re.sub(r'<script src="([^"]+)"></script>','',h)
  pg.set_content(h,wait_until='load')
  pg.evaluate("""()=>{let store={};Object.defineProperty(window,'localStorage',{value:{getItem:k=>store[k]??null,setItem:(k,v)=>store[k]=String(v),removeItem:k=>delete store[k]}});window.__testStore=store;}""")
  for name in ['medspore-icons.js','questions.js']+[str(f.relative_to(site)) for f in sorted((site/'data/runtime').glob('bank-*.js'))]+['app.js']:
   txt=(site/name).read_text()
   if name=='app.js':
    # substitute only image sources to use exactly the bundled bytes in the render harness
    assets={str(f.relative_to(site)):data(str(f.relative_to(site))) for f in (site/'assets').rglob('*') if f.is_file()}
    pg.evaluate('(a)=>{window.__assetMap=a}',assets)
    pg.evaluate("""()=>{new MutationObserver(()=>{document.querySelectorAll('img[src^="assets/"]').forEach(el=>{const d=__assetMap[el.getAttribute('src')];if(d){el.removeAttribute('srcset');el.src=d}})}).observe(document.documentElement,{subtree:true,childList:true})}""")
   pg.add_script_tag(content=txt)
  pg.wait_for_selector('#app h1',timeout=15000)
 log('Browser method: '+method)
 def check(cond,msg):
  assert cond,msg;log('PASS '+msg)
 def act(a,v=None):
  loc=pg.locator(f'button[data-act="{a}"]'+(f'[data-val={json.dumps(v)}]' if v is not None else ''));loc.first.click()
 def nav(s):
  loc=pg.locator(f'button[data-page="{s}"]:visible');
  if loc.count():loc.first.click()
  else:
   pg.locator('#menu').click();pg.locator(f'button[data-page="{s}"]:visible').first.click()
 def body():return pg.locator('#app').inner_text()
 def screenshot(name):pg.screenshot(path=str(out/(name+'.png')),full_page=False)
 def fit():return pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
 def find(id):
  nav('Search');pg.locator('#search').fill(id);pg.wait_for_timeout(200);act('single',id)
 check(pg.evaluate('NEET_QUESTIONS.length')==22555,'22,555 runtime questions')
 check(pg.evaluate('new Set(NEET_QUESTIONS.map(q=>q.id)).size')==22555,'runtime unique IDs')
 for w in [320,390,834,1440]:
  pg.set_viewport_size({'width':w,'height':950});check(fit(),f'Home fits {w}px');
  if w in [390,834,1440]:screenshot('home'+str(w))
 act('subject','BIO11');check('The Living World' in body(),'BIO11 chapter list');act('chapter','The Living World');
 check(pg.locator('[data-act=topic]').count()>0,'topic drilldown');act('topic',pg.locator('[data-act=topic]').first.get_attribute('data-val'));act('subtopic',pg.locator('[data-act=subtopic]').first.get_attribute('data-val'));check(pg.locator('[data-act=micro]').count()>0,'subtopic to micro-topic drilldown');act('micro',pg.locator('[data-act=micro]').first.get_attribute('data-val'));check('Start' in body() or 'Practice' in body(),'micro-topic practice available')
 find('NEET-BIO11-000006');a=pg.evaluate('NEET_QUESTIONS.find(q=>q.id==="NEET-BIO11-000006").answer');act('answer',str(a));act('check');check(pg.locator('.wrong-detail').count()==3,'Biology full distractor explanations');check('Short take' in body(),'Biology short take');screenshot('biology-explanation');act('finish');check('4 / 4 marks' in body(),'Biology +4 scoring')
 find('NEET-PHY11-000006');a=pg.evaluate('NEET_QUESTIONS.find(q=>q.id==="NEET-PHY11-000006").answer');act('answer',str(a));act('check');check('Formula used' in body() and 'Worked solution' in body(),'Physics formula and solution');check(pg.locator('.wrong-detail').count()==0,'Numerical omits distractor explanations');act('bookmark','NEET-PHY11-000006');act('finish');check('4 / 4 marks' in body(),'Physics +4 scoring')
 vid=pg.evaluate('NEET_QUESTIONS.find(q=>q.visual?.startsWith("asset:")).id');find(vid);check(pg.locator('img.academic-visual').count()==1,'SVG question image element');pg.wait_for_timeout(400);check(pg.locator('img.academic-visual').evaluate('(e)=>e.complete&&e.naturalWidth>0'),'SVG loads from bundled local asset');screenshot('physics-visual');act('exit');
 for sid,expected in [('BIO11',10280),('PHY11',6255),('CHM11',6005),('BIO12',5),('PHY12',5),('CHM12',5)]:
  check(pg.evaluate('(sid)=>NEET_QUESTIONS.filter(q=>q.subject===sid).length',sid)==expected,f'{sid} has {expected} loaded records')
 for qid in ['NEET-PHY11-006255','NEET-CHM11-000006','NEET-CHM11-003006','NEET-CHM11-006005']:
  find(qid);check(qid in body(),f'New ID {qid} accessible by search');act('exit')
 for qid in ['NEET-PHY11-003681','NEET-CHM11-000882','NEET-CHM11-004856']:
  find(qid);check(pg.locator('img.academic-visual').count()==1,f'{qid} academic image element');pg.locator('img.academic-visual').evaluate('(e)=>e.decode()');check(pg.locator('img.academic-visual').evaluate('(e)=>e.naturalWidth>0'),f'{qid} new bundled SVG decodes');answer=pg.evaluate('(id)=>NEET_QUESTIONS.find(q=>q.id===id).answer',qid);act('answer',str(answer));act('check');check('Short take' in body(),f'{qid} explanation and takeaway');
  if qid.startswith('NEET-PHY'):check('Formula used' in body() and 'Worked solution' in body(),'New Physics numerical solution');screenshot('physics-visual')
  if qid=='NEET-CHM11-004856':check(pg.locator('.wrong-detail').count()==3,'Chemistry structure full wrong-option text');screenshot('chemistry-visual')
  act('finish');check('4 / 4 marks' in body(),f'{qid} correct scoring')
 nav('Home');act('subject','CHM11');check('Equilibrium' in body() and 'Hydrocarbons' in body(),'Chemistry populated chapter navigation');
 nav('Home');act('subject','PHY11');check('Waves' in body() and 'Gravitation' in body(),'Physics expanded chapter navigation');
 nav('Custom');act('treeclear');pg.locator('input[data-tree]').nth(1).check();pg.locator('select[data-config=format]').select_option(label='Visual');check('Generate' in body(),'Custom visual selection');
 for w in [390,834,1440]:
  pg.set_viewport_size({'width':w,'height':950});check(fit(),f'Custom fits {w}px');
  if w in [390,1440]:screenshot('custom'+str(w))
 act('start','Custom');check(pg.locator('img.academic-visual').count()>0,'Custom filtered session begins with visual');act('exit')
 nav('Daily');check(pg.locator('.option').count()==4 and '1 / 10' in body(),'Daily ten-question player');act('answer','0');act('check');act('day','1');check('1 / 10' in body(),'Previous date Daily available');act('day','0');check(pg.locator('.feedback').count()==1,'Daily answer persists across date switch');act('exit')
 nav('Test');act('exam','Mini Mock');act('start','Test');check(pg.locator('#countdown').count()==1 and '1 / 30' in body(),'Timed 30-question mixed Mini Mock');act('answer','0');act('finish');check('marks' in body(),'Timed result');nav('Insight');act('insub','BIO11');act('inschapter','The Living World');check('Completion' in body() and 'Accuracy' in body(),'Chapter Insight metrics');screenshot('insight-chapter');
 nav('Search');pg.locator('#search').fill('biology');pg.wait_for_timeout(200);check(pg.locator('[data-act=single]').count()<=60,'Paginated search <=60 records');
 nav('Settings');act('toggle','dark');check(pg.evaluate('JSON.parse(localStorage.getItem("neetscore-medspore-v05-test")).settings.dark'),'Dark theme setting saved');check(pg.evaluate('JSON.parse(localStorage.getItem("neetscore-medspore-v05-test")).bookmarks.includes("NEET-PHY11-000006")'),'Bookmark saved to storage interface');log('Real file-origin persistence/reload not tested in inlined harness.')
 check(not errors,'No uncaught JS errors: '+repr(errors));b.close()
(site/'browser-test-log.txt').write_text('\n'.join(logs)+'\n')
