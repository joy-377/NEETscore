from pathlib import Path
import re,json,base64,mimetypes,traceback
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1];logs=[];errs=[]
def check(v,m):
 if not v:raise AssertionError(m)
 logs.append('PASS '+m);print(logs[-1],flush=True)
def inline(p):
 s=p.read_text();return re.sub(r'@import\s+url\(([^)]+)\);',lambda m:inline((p.parent/m[1].strip('\"\'')).resolve()),s)
def data(p):return 'data:'+(mimetypes.guess_type(p.name)[0] or 'application/octet-stream')+';base64,'+base64.b64encode(p.read_bytes()).decode()
def setup(pg,f,lang='en'):
 soup=BeautifulSoup(f.read_text(),'html.parser');
 for t in soup.find_all('script'):t.decompose()
 for t in list(soup.find_all('link')):
  if 'stylesheet' in t.get('rel',[]):
   x=soup.new_tag('style');x.string=inline((f.parent/t['href']).resolve());t.replace_with(x)
  elif 'icon' in t.get('rel',[]) or 'manifest' in t.get('rel',[]):t.decompose()
 for t in soup.find_all('img'):
  p=(f.parent/t.get('src','')).resolve()
  if p.is_file():t['src']=data(p)
  t.attrs.pop('srcset',None)
 base=soup.new_tag('base',href='https://neetsakha.pages.dev/'+f.relative_to(R).as_posix());soup.head.insert(0,base)
 pg.set_content(str(soup),wait_until='domcontentloaded');pg.evaluate('''l=>{let store={};if(l)store['neetscore-ui-language']=l;Object.defineProperty(window,'localStorage',{configurable:true,value:{getItem:k=>store[k]??null,setItem:(k,v)=>store[k]=String(v),removeItem:k=>delete store[k]}});window.__store=store;history.pushState=()=>{};window.confirm=()=>true;window.alert=()=>{};}''',lang)
 pg.on('pageerror',lambda e:errs.append(str(e)))
def run(pg,file):pg.evaluate('(s)=>(0,eval)(s)',(R/file).read_text())
def core(pg):
 for f in ['questions.js','medspore-icons.js','revision.js','config/push.js','next-ui.js']:run(pg,f)
def fresh(ctx,f,lang='en'):
 pg=ctx.new_page();setup(pg,f,lang);return pg
def app(pg,page,qs):
 pg.evaluate('(qs)=>{window.NEET_QUESTIONS=qs;window.NEET_BANK_META={loadedCount:qs.length}}',qs)
 s=(R/'app.js').read_text().replace('const params=new URLSearchParams(location.search);',f'const params=new URLSearchParams("?page={page}");');pg.evaluate('(s)=>(0,eval)(s)',s)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);ctx=b.new_context(viewport={'width':1440,'height':900});pg=fresh(ctx,R/'index.html','');core(pg);run(pg,'home-bootstrap.js');pg.wait_for_timeout(400)
  check(pg.locator('dialog.sakha-dialog[open]').count()==1,'First language popup appears');pg.locator('[data-choice=en]').click();check(pg.locator('[data-install]:visible').count()==2,'Home two install entry points');check(pg.locator('.v24-home .v24-features > *').count()==4,'Study picks four cards');check(pg.locator('#nav:visible .navitem').count()==5,'Laptop five top navigation links');check(pg.evaluate('!window.NEET_QUESTIONS.length'),'Home loads without bank')
  pg.locator('#languageBtn').click();check(pg.evaluate("localStorage.getItem('neetscore-ui-language')")=='hi','Globe toggles Hindi directly');check(pg.locator('html').get_attribute('lang')=='hi','Hindi UI language attribute');check(pg.locator('.sakha-lang-note').count()==0,'No developer language banner');pg.locator('#languageBtn').click();check(pg.evaluate("localStorage.getItem('neetscore-ui-language')")=='en','Globe toggles English directly')
  pg.locator('[data-install]:visible').first.click();check(pg.locator('dialog.sakha-dialog[open]').count()==1,'Install fallback instructions');pg.locator('dialog.sakha-dialog[open] button').click();pg.evaluate("window.dispatchEvent(new Event('appinstalled'))");pg.wait_for_timeout(100);check(pg.locator('[data-install]:visible').count()==0,'Install buttons hide after simulated installation event')
  for w in [320,390,768,1024,1440]:
   pg.set_viewport_size({'width':w,'height':900});pg.wait_for_timeout(70);check(pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),f'Home {w}px no horizontal overflow');check(pg.locator(('#bottom' if w<=760 else '#nav')+':visible .navitem').count()==5,f'Home {w}px five visible nav items')
  pg.set_viewport_size({'width':390,'height':844});pg.locator('#menu').click();check(pg.locator('#drawer .sakha-drawer-bottom [data-language]').count()==1,'Mobile drawer language control at bottom');pg.locator('[data-sakha-close]').click();pg.close()
  h=json.loads((R/'production/hindi-coverage.json').read_text())['translatedPaths'][0];f=R/'practice'/h/'index.html';hf=R/'hi/practice'/h/'index.html';pg=fresh(ctx,f);run(pg,'medspore-icons.js');run(pg,'practice-review.js');run(pg,'revision.js');run(pg,'next-ui.js');check(pg.locator('.practice-question:visible').count()==1,'Static English one question interactive');check(pg.locator('.practice-question').count()==15,'Static set all 15 questions retained');check(pg.locator('a.sakha-lang-alternate').get_attribute('hreflang')=='hi','English static has real Hindi alternate link');check((f.parent/pg.locator('body').get_attribute('data-lang-alt')).resolve()==hf.resolve(),'Locale target exists');pg.close()
  pg=fresh(ctx,hf,'en');run(pg,'medspore-icons.js');run(pg,'practice-review.js');run(pg,'revision.js');run(pg,'next-ui.js');check('अंकुर' in pg.locator('.practice-question:visible h2').inner_text(),'Hindi static actual translated question');check(pg.locator('.practice-question:visible .option').count()==4,'Hindi four options');check(pg.locator('html').get_attribute('lang')=='hi','Hindi route sets locale on direct entry');pg.locator('.practice-question:visible .option').nth(1).click();check(pg.locator('.practice-question:visible .practice-answer:visible').count()==1,'Hindi answer reveal');check(pg.evaluate("JSON.parse(localStorage.getItem('neetscore-medspore-v05-test')).attempts.length===1"),'Hindi static uses shared progress');check(pg.locator('a.sakha-lang-alternate').get_attribute('hreflang')=='en','Hindi route has English alternate');pg.set_viewport_size({'width':390,'height':844});check(pg.locator('#bottom:visible .navitem').count()==5,'Hindi static five mobile nav links');check(pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),'Hindi static mobile no overflow');pg.close()
  pg=fresh(ctx,R/'index.html');core(pg);run(pg,'data/daily/ids.js');run(pg,'data/daily/pool.js');pg.evaluate('window.NEET_DAILY_ONLY=true;window.NEET_QUESTIONS=window.NEET_DAILY_POOL;window.NEET_BANK_META={loadedCount:window.NEET_QUESTIONS.length}');s=(R/'app.js').read_text().replace('const params=new URLSearchParams(location.search);','const params=new URLSearchParams("?page=Daily");');pg.evaluate('(s)=>(0,eval)(s)',s);check(pg.locator('.question-stem:visible').count()==1,'Daily Dose direct lightweight quiz');check(pg.locator('.neet-daily-dates button').count()==5,'Daily five dates intact');pg.close()
  pool={}
  for f in sorted((R/'data/packs').glob('*/part-*.js')):
   _,qs=json.loads('['+re.search(r'window\.NEETRegisterChunk\((.*)\);\s*$',f.read_text(),re.S)[1]+']')
   for q in qs:
    if q.get('status')=='demo':continue
    a=pool.setdefault(q['subject'],[])
    if len(a)<100:a.append(q)
   if len(pool)==6 and all(len(a)>=100 for a in pool.values()):break
  qs=[q for a in pool.values() for q in a];pg=fresh(ctx,R/'index.html');core(pg);app(pg,'Custom',qs);pg.wait_for_timeout(80);pg.set_viewport_size({'width':390,'height':844});check(pg.locator('.class-tree .q-sub').count()==6,'Custom six visible subjects');check(pg.locator('[data-fold="Question count"] summary small').inner_text()=='20','Default 20 questions');check(pg.locator('[data-fold="Attempts"] summary small').inner_text()=='All','Default All attempts');check(pg.locator('[data-fold="Attempts"][open]').count()==0,'Attempt collapsed by default');pg.locator('[data-fold="Attempts"] summary').click();check(pg.locator('[data-pool]:visible').count()==4,'Attempt expands four options');pg.locator('[data-fold="Question count"] summary').click();pg.wait_for_timeout(80);pg.locator('[data-act=countcustom]').click();check(pg.locator('[data-config=count]:visible').count()==1,'Custom count editable');pg.locator('[data-act=countpreset][data-val="25"]').click();check(pg.locator('[data-fold="Question count"] summary small').inner_text()=='25','Preset count changes');pg.locator('[data-fold="Exam marking"] summary').click();check(pg.locator('[data-config=marking]:visible').count()==1,'Exam marking expands');check(pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),'Custom mobile no horizontal overflow');pg.locator('#menu').click();pg.locator('#drawer [data-page=Flashcards]').click();check(pg.locator('.flashcard').count()==0,'Flashcard starts with focused selector');pg.locator('[data-flash=flashSubject]').select_option('BIO11');check(pg.locator('[data-flash=flashChapter] option').count()>1,'Flashcard subject-specific chapters');pg.locator('[data-flash=flashChapter]').select_option(index=1);check(pg.locator('[data-flash=flashTopic] option').count()>1,'Flashcard chapter-specific topics');pg.locator('[data-flash=flashTopic]').select_option(index=1);pg.locator('[data-act=flashstart]').click();check(pg.locator('.flashcard:visible').count()==1,'Filtered deck opens');q=pg.locator('.flashcard p').inner_text();pg.locator('[data-act=flashflip]').click();check(pg.locator('.flashcard.revealed:visible').count()==1,'Answer changes card style');check(pg.locator('.flashcard p').inner_text()!=q,'Answer text replaces question');pg.locator('[data-act=flashmove][data-val="1"]').click();check(pg.locator('.flashcard.revealed').count()==0,'Next card starts unrevealed');pg.locator('#bottom [data-page=Test]').click();check(pg.locator('.test-full').count()==1 and pg.locator('.test-mini').count()==1,'Mock and mini have distinct style classes');pg.locator('[data-val="testTab|Subject-wise Tests"]').click();check(pg.locator('.ms-test-choice-icon img').count()==6,'Test subject icons match home icons');pg.locator('#menu').click();pg.locator('#drawer [data-page=Articles]').click();check('More articles are coming' in pg.locator('#app').inner_text(),'Article placeholder only');pg.locator('#menu').click();pg.locator('#drawer [data-page=PYQ]').click();check('More papers are coming' in pg.locator('#app').inner_text(),'PYQ placeholder only');check(not errs,'No browser page errors in completed embedded checks');b.close()
except Exception as e:
 print('FAIL',repr(e),flush=True);traceback.print_exc();print('PAGE ERRORS',errs,flush=True);logs.append('FAIL '+repr(e))
finally:(R/'production/NEXT-BROWSER-QA.txt').write_text('\n'.join(logs)+'\n')
