from pathlib import Path
import re,json,mimetypes,base64,time
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1];out=root/'qa-screenshots';out.mkdir(exist_ok=True)
def uri(p):return 'data:'+(mimetypes.guess_type(p.name)[0] or 'application/octet-stream')+';base64,'+base64.b64encode(p.read_bytes()).decode()
def css(p):
 s=p.read_text();s=re.sub(r'@import\s+url\(([^)]+)\);',lambda m:css((p.parent/m[1].strip('\"\'' )).resolve()),s)
 def rep(m):
  f=(p.parent/m[1].strip('\"\'')).resolve();return 'url('+uri(f)+')' if f.is_file() and f.is_relative_to(root) else m[0]
 return re.sub(r'url\(([^)]+)\)',rep,s)
def check(v,msg):
 if not v: raise AssertionError(msg)
 print('PASS '+msg,flush=True)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);ctx=b.new_context(viewport={'width':1440,'height':1000});pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
 def setup(f):
  h=f.read_text();scripts=re.findall(r'<script src="([^\"]+)"[^>]*></script>',h);h=re.sub(r'<script src="[^\"]+"[^>]*></script>','',h);h=re.sub(r'<link rel="stylesheet" href="([^\"]+)">',lambda m:'<style>'+css((f.parent/m[1]).resolve())+'</style>',h);h=re.sub(r'<link rel="(?:icon|manifest)"[^>]*>','',h)
  def im(m):
   fp=(f.parent/m[1]).resolve();return 'src="'+uri(fp)+'"' if fp.is_relative_to(root) and fp.is_file() else m[0]
  h=re.sub(r'src="([^\"]+)"',im,h);pg.set_content(h,wait_until='domcontentloaded');pg.evaluate('''()=>{let store={};Object.defineProperty(window,'localStorage',{configurable:true,value:{getItem:k=>store[k]??null,setItem:(k,v)=>store[k]=String(v),removeItem:k=>delete store[k]}});window.__testStore=store;history.pushState=()=>{};}''');return scripts
 f=root/'index.html';scripts=setup(f)
 for n in scripts:
  if n in ['home-bootstrap.js','revision.js','medspore-icons.js','config/site.js','questions.js']:pg.evaluate('(s)=>(0,eval)(s)',(f.parent/n).read_text())
 check(pg.locator('.v26-daily-action').count()==4,'4 Daily Learning tiles');check(pg.locator('.toolkit-btn').count()==8,'8 toolkit tiles');check(pg.locator('.subject-group .subject').count()==6,'6 subjects');check(pg.evaluate('!window.NEET_QUESTIONS?.length'),'Home shell without loaded questions');pg.screenshot(path=str(out/'revision-home1440.png'))
 pg.set_viewport_size({'width':390,'height':844});check(pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),'Home 390 px no overflow');pg.screenshot(path=str(out/'revision-home390.png'))
 pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));pg.set_viewport_size({'width':1440,'height':1000});f=next((root/'practice').glob('*/*/*/*/*/*/index.html'));scripts=setup(f)
 for n in scripts:pg.evaluate('(s)=>(0,eval)(s)',(f.parent/n).resolve().read_text())
 check(pg.locator('.practice-question:visible').count()==1,'Static single-question view');pg.locator('.practice-question:visible .option').first.click();check(pg.locator('.practice-question:visible .practice-answer:visible').count()==1,'Static feedback');check(pg.evaluate('JSON.parse(localStorage.getItem("neetscore-medspore-v05-test")).attempts.length')==1,'Shared storage schema attempt write');pg.locator('#saveQ').click();check(pg.evaluate('JSON.parse(localStorage.getItem("neetscore-medspore-v05-test")).bookmarks.length')==1,'Shared storage schema bookmark write');pg.screenshot(path=str(out/'revision-static1440.png'));pg.locator('#theme').click();check(pg.locator('html').get_attribute('data-theme')=='dark','Static theme toggle');pg.screenshot(path=str(out/'revision-static-dark1440.png'));pg.locator('#paletteOpen').click();check(pg.locator('#paletteGrid button').count()==pg.locator('.practice-question').count(),'Palette counts');pg.locator('#closePalette').click();pg.locator('#readAll').click();check(pg.locator('.practice-question:visible').count()==pg.locator('.practice-question').count(),'Read all');pg.locator('#readAll').click();pg.set_viewport_size({'width':390,'height':844});check(pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),'Static 390 px no overflow');pg.screenshot(path=str(out/'revision-static390.png'));check(not errs,'No script exceptions in embedded checks');b.close()
