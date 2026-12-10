from playwright.sync_api import sync_playwright
from pathlib import Path
import re,base64,mimetypes
root=Path(__file__).resolve().parents[1]
output=root/'qa-screenshots'
output.mkdir(exist_ok=True)
html=(root/'index.html').read_text()
def data(p):
 path=root/p; return 'data:'+ (mimetypes.guess_type(path.name)[0] or 'application/octet-stream')+';base64,'+base64.b64encode(path.read_bytes()).decode()
def css(m):
 p=m.group(1);t=(root/p).read_text()
 if p=='css/base.css': t=re.sub(r'@import url\([\'\"]([^\'\"]+)[\'\"]\);',lambda m:(root/'css'/m.group(1)).read_text(),t)
 return '<style>'+t+'</style>'
html=re.sub(r'<link rel="stylesheet" href="([^"]+)">',css,html)
html=re.sub(r'<link rel="(?:icon|manifest)"[^>]*>','',html)
html=html.replace('src="assets/favicon.svg"','src="'+data('assets/favicon.svg')+'"')
def script(m):
 p=m.group(1);t=(root/p).read_text();
 if p=='app.js':
  # dynamic images are intercepted by setting data URI on rendered elements, including template art paths.
  for f in ['medical-study.webp','medical-study-small.webp','biology.svg','physics.svg','chemistry.svg']:
   t=t.replace('assets/ui-art/'+f,data('assets/ui-art/'+f))
  # template subject-card icon substitution; test via image URL lookup
  t=t.replace('src="assets/ui-art/${art}.svg"','src="${({biology:'+repr(data('assets/ui-art/biology.svg'))+',physics:'+repr(data('assets/ui-art/physics.svg'))+',chemistry:'+repr(data('assets/ui-art/chemistry.svg'))+'})[art]}"')
  t=t.replace('src="assets/favicon.svg"','src="'+data('assets/favicon.svg')+'"')
 return '<script>'+t+'</script>'
html=re.sub(r'<script src="([^"]+)"></script>',script,html)
html=html.replace('<script>','<script>',1)
# test document in about:blank; storage polyfill only because origin-less test environment.
html=html.replace('<body>','<body><script>const _store={};Object.defineProperty(window,"localStorage",{value:{getItem:k=>_store[k]??null,setItem:(k,v)=>_store[k]=String(v),removeItem:k=>delete _store[k]}});</script>',1)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=__import__('os').environ.get('CHROMIUM_PATH') or '/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);pg=b.new_page(viewport={'width':1440,'height':900});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('dialog',lambda d:d.accept());pg.set_content(html,wait_until='load');pg.wait_for_timeout(200);print('home',pg.locator('#app').inner_text()[:500]);print('errs',errs);print('img',pg.locator('.v26-hero-art').evaluate('(el)=>[el.complete,el.naturalWidth,el.getBoundingClientRect().width,el.getBoundingClientRect().height]'));pg.screenshot(path=str(output/'home1440.png'),full_page=True)
 for w in [834,390,320]:
  pg.set_viewport_size({'width':w,'height':844});pg.wait_for_timeout(50);print('width',w,pg.evaluate('document.documentElement.scrollWidth'));pg.screenshot(path=str(output/f'home{w}.png'),full_page=True)
 pg.set_viewport_size({'width':1440,'height':900});pg.locator('#nav button[data-page="Custom"]').click();pg.locator('.q-expand').first.click();pg.screenshot(path=str(output/'custom1440.png'),full_page=True);print('custom expanded',pg.locator('.q-expand').count());pg.locator('[data-act="treeall"]').click();print('custom count',pg.locator('.v24-qbank-summary').inner_text());pg.locator('[data-act="start"][data-val="Custom"]').click();print('quiz',pg.locator('#app').inner_text()[:250]);pg.locator('[data-act="answer"]').first.click();pg.locator('[data-act="check"]').click();assert pg.locator('.feedback').count()==1;pg.locator('[data-act="bookmark"]').first.click();pg.locator('[data-act="finish"]').first.click();print('result',pg.locator('#app').inner_text()[:250]);pg.locator('#nav button[data-page="Insight"]').click();print('insight',pg.locator('#app').inner_text()[:350]);pg.screenshot(path=str(output/'insight1440.png'),full_page=True);pg.locator('[data-act="insub"]').first.click();pg.locator('[data-act="inschapter"]').first.click();print('chapter',pg.locator('#app').inner_text()[:200]);pg.locator('#nav button[data-page="Daily"]').click();print('daily',pg.locator('#app').inner_text()[:300]);pg.locator('[data-act="day"][data-val="2"]').click();print('past',pg.locator('#app').inner_text()[:200]);assert pg.locator('.palette button').count()==10;pg.locator('[data-act="answer"]').first.click();pg.locator('[data-act="exit"]').click();pg.locator('#nav button[data-page="Daily"]').click();pg.locator('[data-act="day"][data-val="2"]').click();assert pg.locator('.option.selected').count()==1;pg.locator('[data-act="finish"]').first.click();pg.locator('#nav button[data-page="Test"]').click();pg.locator('[data-act="exam"][data-val="Mini Mock"]').click();pg.locator('[data-act="start"][data-val="Test"]').click();assert pg.locator('.palette button').count()==30;assert pg.locator('#countdown').count()==1;pg.locator('[data-act="answer"]').nth(2).click();pg.locator('[data-act="finish"]').first.click();pg.locator('#headeravatar').click();pg.locator('[data-act="editprofile"]').click();pg.locator('#displayname').fill('Asha');pg.locator('[data-act="savename"]').click();assert 'Asha' in pg.locator('#app').inner_text();pg.screenshot(path=str(output/'profile1440.png'),full_page=True);pg.locator('#nav button[data-page="Home"]').click();assert 'Asha' in pg.locator('.v26-greeting').inner_text();pg.locator('#menu').click();pg.locator('#drawer button[data-page="Settings"]').click();pg.locator('#app [data-act="toggle"][data-val="dark"]').click();assert pg.locator('html').get_attribute('data-theme')=='dark';pg.locator('#nav button[data-page="Home"]').click();pg.screenshot(path=str(output/'dark1440.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});pg.locator('#bottom button[data-page="Custom"]').click();pg.screenshot(path=str(output/'custom390.png'),full_page=True);print('mobile custom overflow',pg.evaluate('document.documentElement.scrollWidth'));print('errors',errs);assert not errs;print('PASS');b.close()
