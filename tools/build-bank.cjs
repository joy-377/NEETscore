/* Local/offline NEETScore bank builder; preserves raw questions and stable IDs. */
const fs=require('node:fs'),path=require('node:path'),root=path.resolve(__dirname,'..');
const d=JSON.parse(fs.readFileSync(path.join(root,'data/questions.json'),'utf8'));
if(d.schema!=='neetscore-bank-v2-integrated'||!Array.isArray(d.subjects)||!Array.isArray(d.questions))throw Error('Unsupported bank schema');
const ss=new Set(d.subjects.map(s=>s.id)),ids=new Set();
if(ss.size!==6||d.subjects.reduce((n,s)=>n+s.target,0)!==50000)throw Error('Invalid subjects');
const keys=['id','subject','chapter','topic','subtopic','micro','difficulty','questionType','text','options','answer','explanation','explanationType','wrongOptionExplanations','formula','workedSolution','shortTake','examTrick','visual','visualId','referenceSection','batch','status','reviewStatus','generationMethod'];
const runtime=[];
for(const q of d.questions){
 if(typeof q.id!=='string'||ids.has(q.id)||!ss.has(q.subject))throw Error('Duplicate or invalid ID '+q.id);ids.add(q.id);
 if(!['chapter','topic','micro','text','explanation'].every(k=>typeof q[k]==='string'&&q[k].trim())||!['Easy','Medium','Hard','Rank Booster'].includes(q.difficulty)||!Array.isArray(q.options)||q.options.length!==4||new Set(q.options).size!==4||!Number.isInteger(q.answer)||q.answer<0||q.answer>3)throw Error('Invalid question '+q.id);
 for(const w of q.wrongOptionExplanations||[])if(w.optionIndex===q.answer||w.optionText!==q.options[w.optionIndex]||!w.explanation)throw Error('Wrong option mapping '+q.id);
 let r=Object.fromEntries(keys.filter(k=>q[k]!==undefined).map(k=>[k,q[k]]));r.subtopic=r.subtopic||'General concepts';r.visual=r.visual||null;r.sourceSection=q.sourceReference?.section||q.referenceSection||'';
 if(r.visual&&!['motion','circuit','benzene'].includes(r.visual)){
  const m=/^(?:asset:|assets\/questions\/)(IMG-(?:PHY11-\d{6}|CHM11-B(?:12|13)-\d{4}))(?:\.svg)?$/.exec(r.visual);
  if(!m||q.visualId&&q.visualId!==m[1]||!fs.existsSync(path.join(root,'assets/questions',m[1]+'.svg')))throw Error('Missing visual '+q.id);
  r.visual='asset:'+m[1];
 }
 runtime.push(r);
}
if(d.metadata.productionDraftCount+d.metadata.demoCount!==runtime.length||d.metadata.loadedCount!==runtime.length)throw Error('Metadata count mismatch');
const serialise=x=>JSON.stringify(x).replace(/</g,'\\u003c').replace(/\u2028/g,'\\u2028').replace(/\u2029/g,'\\u2029');
const dir=path.join(root,'data/runtime');fs.mkdirSync(dir,{recursive:true});
for(const name of fs.readdirSync(dir))if(/^bank-\d{3}\.js$/.test(name))fs.unlinkSync(path.join(dir,name));
const files=[];const CHUNK=1000;
for(let i=0;i<runtime.length;i+=CHUNK){const f='bank-'+String(files.length+1).padStart(3,'0')+'.js';files.push('data/runtime/'+f);fs.writeFileSync(path.join(dir,f),'/* Generated question bank chunk. */\nwindow.NEET_QUESTIONS.push(...'+serialise(runtime.slice(i,i+CHUNK))+');\n');}
fs.writeFileSync(path.join(root,'questions.js'),'/* Generated bank bootstrap; never renumber IDs. */\nwindow.NEET_SUBJECTS='+serialise(d.subjects)+';\nwindow.NEET_BANK_META='+serialise(d.metadata)+';\nwindow.NEET_QUESTIONS=[];\n');
const index=path.join(root,'index.html');let html=fs.readFileSync(index,'utf8');html=html.replace(/<script src="data\/runtime\/bank-\d{3}\.js"><\/script>/g,'');html=html.replace('<script src="questions.js"></script>','<script src="questions.js"></script>'+files.map(f=>'<script src="'+f+'"></script>').join(''));fs.writeFileSync(index,html);
// New cache name avoids using a stale V0.5 runtime. Local file mode does not use service workers.
const sw=path.join(root,'sw.js');const core=['./','./index.html','./styles.css','./css/base.css','./css/light-theme.css','./css/dark-theme.css','./css/premium.css','./css/neet.css','./medspore-icons.js','./questions.js',...files.map(f=>'./'+f),'./app.js','./pwa.js','./manifest.webmanifest','./assets/favicon.svg','./assets/ui-art/medical-study.webp','./assets/ui-art/medical-study-small.webp','./assets/ui-art/biology.svg','./assets/ui-art/physics.svg','./assets/ui-art/chemistry.svg','./assets/ui-art/white-coat.svg'];
const visualFiles=[...new Set(runtime.filter(q=>q.visual?.startsWith('asset:')).map(q=>'./assets/questions/'+q.visual.slice(6)+'.svg'))];
for(const f of [...core,...visualFiles])if(f!=='./'&&!fs.existsSync(path.join(root,f)))throw Error('Missing cache file '+f);
fs.writeFileSync(sw,`const CACHE='neetscore-medspore-demo-v051-${runtime.length}';const files=${JSON.stringify([...core,...visualFiles])};self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(files)).then(()=>self.skipWaiting())));self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('neetscore-medspore-demo-')&&k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));self.addEventListener('fetch',e=>{if(e.request.method!=='GET'||new URL(e.request.url).origin!==location.origin)return;e.respondWith(caches.match(e.request).then(r=>r||fetch(e.request)))});\n`);
console.log('PASS '+ids.size+' unique IDs; '+runtime.filter(q=>q.visual).length+' visual questions including demos; '+files.length+' runtime chunks; all assets exist.');
