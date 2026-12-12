from pathlib import Path
import collections,json,html,hashlib,re
ROOT=Path(__file__).resolve().parents[1]
E=lambda s:html.escape(str(s if s is not None else ''),quote=True)
qs=[]
for p in sorted((ROOT/'data/packs').glob('*/part-*.js')):
 s=p.read_text();qs+=json.loads(s.split('window.NEETRegisterChunk(',1)[1].split(',',1)[1].rstrip().removesuffix(');'))
assert len({q['id'] for q in qs})==len(qs)
qs=[q for q in qs if q['status']!='demo'];groups=collections.defaultdict(list)
for q in qs:groups[tuple(q[k] for k in ('subject','unit','chapter','topic','subtopic','micro'))].append(q)
base=ROOT/'practice';base.mkdir(exist_ok=True)
reg={}; nodes=collections.defaultdict(list)
# Stable hash suffix avoids slug collisions; path independent of source ordering.
def slug(s):return (re.sub('[^a-z0-9]+','-',s.lower()).strip('-')[:12] or 'group')
def route(k):return '/'.join(slug(x)+'-'+hashlib.sha256(x.encode()).hexdigest()[:6] for x in k)
nav=[('Home','Home','home'),('Daily','Daily','zap'),('Custom','Custom','book'),('Test','Test','target'),('Insight','Insight','chart')]
features=[('Daily Dose','Daily','zap','blue'),('Mock Tests','Test','target','purple'),('Custom QBank','Custom','book','teal'),('All Subjects','Home','grid','gold'),('Saved Library','Bookmarks','bookmark','blue'),('Smart Revision','Revision','refresh','purple')]
def shell(title,body,depth):
 r='../'*depth; links=''.join(f'<a class="navitem" href="{r}index.html?page={v}" data-icon="{i}">{n}</a>' for n,v,i in nav);drawer=''.join(f'<a class="menuitem" href="{r}index.html?page={v}" data-icon="{i}">{n}</a>' for n,v,i in nav+[(n,v,i) for n,v,i,_ in features]+[(n,v,i) for n,v,i in [('Profile','Profile','user'),('Mistake Vault','Mistakes','refresh'),('Settings','Settings','settings'),('Flashcards','Flashcards','layers'),('Study Notes','Notes','notebook'),('Study Articles','Articles','book'),('Search','Search','search'),('Test History','History','clock')]])
 return f'<!doctype html><html lang="en" data-theme="light"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex,follow"><title>{E(title)} | NeetSakha review</title><link rel="icon" href="{r}assets/favicon.svg"><link rel="stylesheet" href="{r}styles.css"><link rel="stylesheet" href="{r}css/base.css"><link rel="stylesheet" href="{r}css/premium.css"><link rel="stylesheet" href="{r}css/neet.css"><link rel="stylesheet" href="{r}css/practice-review.css"><link rel="stylesheet" href="{r}css/sakha.css"></head><body data-root="{r}"><header class="top app-topbar"><div class="brand"><button id="openDrawer" class="icon-btn" aria-label="Menu">☰</button><a href="{r}index.html"><img src="{r}assets/favicon.svg" width="34" height="34" alt=""> <strong>Neet<span>Sakha</span></strong></a></div><nav id="nav">{links}</nav><div class="headright"><span id="streak">🔥 0</span><button class="icon-btn" id="theme" aria-label="Theme">◐</button><a class="icon-btn" href="{r}index.html?page=Profile" aria-label="Profile">👤</a></div></header><main class="page-container">{body}</main><nav id="bottom">{links}</nav><dialog id="drawerDialog"><button id="closeDrawer" class="btn alt">Close ×</button><h2>NeetSakha</h2>{drawer}</dialog><footer><a href="{r}about.html">About</a> · <a href="{r}privacy-policy.html">Privacy Policy</a> · <a href="{r}terms.html">Terms and Conditions</a></footer><script src="{r}medspore-icons.js"></script><script src="{r}practice-review.js"></script><script src="{r}revision.js"></script></body></html>'
def answer(q):
 s='<p>'+E(q['explanation'])+'</p>'
 for k,t in [('formula','Formula'),('workedSolution','Worked solution'),('shortTake','Short take'),('examTrick','Exam trick')]:
  v=q.get(k)
  if v:s+=f'<h3>{t}</h3>'+(''.join('<p>'+E(x)+'</p>' for x in v) if isinstance(v,list) else '<p>'+E(v)+'</p>')
 w=q.get('wrongOptionExplanations') or []
 if w:s+='<h3>Why other options are incorrect</h3>'+''.join(f'<p><b>{chr(65+x["optionIndex"])}. {E(x["optionText"])}</b> — {E(x["explanation"])}</p>' for x in w)
 if q.get('referenceSection'):s+='<p class="small">Source mapping: '+E(q['referenceSection'])+'</p>'
 return s
for k,items in sorted(groups.items()):
 items.sort(key=lambda q:q['id']);path=route(k);d=base/path;d.mkdir(parents=True,exist_ok=True);reg[path]=[q['id'] for q in items]
 for i in range(len(k)):nodes[k[:i]].append(k[:i+1])
 r='../'*(len(k)+1); cards=''.join(f'<a class="practice-feature {c}" href="{r}index.html?page={v}" data-icon="{ic}"><strong>{n}</strong><span>Explore →</span></a>' for n,v,ic,c in features)
 siblings=[x for x in sorted(groups) if x[:-1]==k[:-1] and x!=k][:6];related=''.join(f'<a class="practice-related" href="{r}practice/{route(x)}/index.html"><strong>{E(x[-1])}</strong><small>{len(groups[x])} MCQs</small><span>→</span></a>' for x in siblings)
 content=[]
 for i,q in enumerate(items):
  vis=q.get('visual'); image=''
  if vis:
   v=vis.removeprefix('asset:').removeprefix('assets/questions/');v=v if '.' in v else v+'.svg';assert (ROOT/'assets/questions'/v).exists(),v;image=f'<img class="practice-image" src="{r}assets/questions/{E(v)}" loading="lazy" alt="{E(q.get("visualDescription") or "Question diagram")}">'
  content.append(f'<article class="card practice-question" id="{E(q["id"])}" data-answer="{q["answer"]}"><div class="row"><span class="tag">{E(q["difficulty"])}</span><span>{i+1} / {len(items)}</span></div><h2 class="question-stem">{E(q["text"])}</h2>{image}<div class="practice-options">'+''.join(f'<button class="option" data-option="{j}"><span class="letter">{chr(65+j)}</span><span>{E(o)}</span></button>' for j,o in enumerate(q['options']))+f'</div><section class="practice-answer"><p><strong>Correct answer: {chr(65+q["answer"])}. {E(q["options"][q["answer"]])}</strong></p>{answer(q)}</section></article>')
 crumbs=' / '.join(f'<a href="{r}practice/{route(k[:i])}/index.html">{E(k[i-1])}</a>' for i in range(1,len(k)))
 body=f'<p class="practice-hook"><a href="{r}index.html">Explore NeetSakha →</a></p><div class="crumb">{crumbs}</div><h1>{E(k[-1])}</h1><p>{len(items)} MCQs · Editorial review only</p><div class="practice-layout"><section><div class="card practice-controls" hidden><div class="row"><strong id="counter"></strong><span id="score"></span><button class="btn alt" id="paletteOpen">▦</button><button class="btn alt" id="saveQ">☆ Save</button></div><progress id="progress" max="{len(items)}" value="0"></progress><div class="practice-actions"><button id="findOpen">⌕ Find</button><button id="readAll">Read all</button><button id="shareQ">Share</button></div></div>{"".join(content)}<div class="practice-actions" id="practiceNav" hidden><button class="btn alt" id="previous">Previous</button><button class="btn alt" id="skip">Skip</button><button class="btn" id="next">Next</button></div><p id="practiceStatus" role="status"></p></section><aside><h2>Explore &amp; Practice</h2><div class="practice-features">{cards}</div><section class="card practice-continue"><h2>Continue Learning</h2>{related}<a class="btn alt" href="../index.html">Explore full subtopic →</a></section></aside></div><dialog id="paletteDialog"><button class="btn alt" id="closePalette">Close ×</button><h2>Question palette</h2><div id="paletteGrid"></div></dialog><dialog id="findDialog"><button class="btn alt" id="closeFind">Close ×</button><h2>Find question</h2><input id="findInput" type="search" placeholder="Question number, ID or text"><div id="findResults"></div></dialog>'
 (d/'index.html').write_text(shell(k[-1],body,len(k)+1),encoding='utf-8')
for k,children in nodes.items():
 d=base/route(k);d.mkdir(parents=True,exist_ok=True);r='../'*(len(k)+1);kids=sorted(set(children));body=f'<p><a href="{r}index.html">Home</a> / <a href="{r}practice/index.html">Question Bank</a></p><h1>{E(k[-1] if k else "Question Bank")}</h1><div class="practice-features hub-grid">'+''.join(f'<a class="practice-feature {("teal","blue","purple","gold")[i%4]}" href="{r}practice/{route(c)}/index.html"><strong>{E(c[-1])}</strong><span>{sum(len(v) for g,v in groups.items() if g[:len(c)]==c)} MCQs →</span></a>' for i,c in enumerate(kids))+'</div>'; (d/'index.html').write_text(shell(k[-1] if k else 'Question Bank',body,len(k)+1),encoding='utf-8')
(ROOT/'production/static-registry.json').write_text(json.dumps(reg,ensure_ascii=False,indent=1));print(json.dumps(dict(questions=len(qs),sets=len(groups),hubs=len(nodes),minimum=min(map(len,groups.values())),maximum=max(map(len,groups.values())),visual=sum(bool(q.get('visual')) for q in qs),subjects=dict(collections.Counter(q['subject'] for q in qs))),indent=2))
