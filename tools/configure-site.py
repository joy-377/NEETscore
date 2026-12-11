"""Prepare SEO for a chosen HTTPS domain. Defaults keep all draft pages noindex."""
from pathlib import Path
import json,re,html,urllib.parse,xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1];p=root/'config/site-config.json';cfg=json.loads(p.read_text());url=cfg.get('siteUrl','').strip().rstrip('/')
if url:
 u=urllib.parse.urlparse(url)
 if u.scheme!='https' or not u.netloc or u.username or u.password or u.path or u.query or u.fragment or any(c.isspace() for c in url):raise SystemExit('siteUrl must be the actual HTTPS site origin, e.g. https://your-real-domain.example (no path).')
public=bool(url and cfg.get('publishPublicPages'));publisher=cfg.get('adsensePublisher','');assert re.fullmatch(r'ca-pub-\d{16}',publisher),'Invalid publisher ID'
# App stays noindex while questions await academic approval. Static MCQ pages are not generated.
static=['about.html','privacy-policy.html','terms.html','editorial-policy.html','contact.html','study.html']+[f'subjects/{s}/index.html' for s in ['bio11','phy11','chm11','bio12','phy12','chm12']]
# Public static pages only; privacy/terms/contact not ad placements. Explicit opt-in after site approval and consent setup.
ads=bool(public and cfg.get('adsenseEnabled') and cfg.get('adsenseSiteApproved') and cfg.get('consentReady'))
contact=cfg.get('contactEmail','').strip();token=cfg.get('googleSiteVerification','').strip()
if contact and not re.fullmatch(r'[^\s@<>]+@[^\s@<>]+\.[^\s@<>]+',contact):raise SystemExit('Invalid contact email')
for rel in ['index.html','404.html']+static:
 f=root/rel;s=f.read_text(encoding='utf-8');s=re.sub(r'\s*<!-- NEET-SEO-BEGIN -->.*?<!-- NEET-SEO-END -->','',s,flags=re.S);s=re.sub(r'<meta name="robots"[^>]*>','',s);s=re.sub(r'<meta name="google-adsense-account"[^>]*>','',s)
 indexable=rel in static and public
 route=('/' if rel=='index.html' else '/'+rel.removesuffix('index.html') if rel.endswith('/index.html') else '/'+rel)
 block=['<!-- NEET-SEO-BEGIN -->',f'<meta name="robots" content="{"index,follow" if indexable else "noindex,follow"}">',f'<meta name="google-adsense-account" content="{html.escape(publisher)}">']
 if url and rel!='404.html':block.extend([f'<link rel="canonical" href="{html.escape(url+route)}">',f'<meta property="og:url" content="{html.escape(url+route)}">'])
 if rel=='index.html' and token and url:block.append(f'<meta name="google-site-verification" content="{html.escape(token)}">')
 if ads and rel=='study.html':block.append(f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={publisher}" crossorigin="anonymous"></script>')
 block.append('<!-- NEET-SEO-END -->');s=s.replace('</head>','\n'+'\n'.join(block)+'\n</head>',1)
 if rel=='contact.html':s=re.sub(r'<!-- OWNER-CONTACT-BEGIN -->.*?<!-- OWNER-CONTACT-END -->','<!-- OWNER-CONTACT-BEGIN -->'+(f'<p>Email: <a href="mailto:{html.escape(contact)}">{html.escape(contact)}</a></p>' if contact else '<p>Publisher contact email has not been configured in this private review build. Use Report inside the app; export progress to share the local report with the owner.</p>')+'<!-- OWNER-CONTACT-END -->',s,flags=re.S)
 f.write_text(s,encoding='utf-8')
# Actual owner-supplied publisher line, updated only if explicitly changed in configuration.
(root/'ads.txt').write_text(f'google.com, {publisher[3:]}, DIRECT, f08c47fec0942fa0\n',encoding='ascii')
robots='User-agent: *\nAllow: /\nDisallow: /data/\nDisallow: /production/\nDisallow: /tools/\nDisallow: /config/\nDisallow: /qa-screenshots/\n'
if public:robots+='Sitemap: '+url+'/sitemap.xml\n'
else:robots+='# Sitemap submission disabled until actual domain and public-page approval are configured.\n'
(root/'robots.txt').write_text(robots,encoding='utf-8')
ns='http://www.sitemaps.org/schemas/sitemap/0.9';ET.register_namespace('',ns);r=ET.Element('{'+ns+'}urlset')
if public:
 for rel in static:
  e=ET.SubElement(r,'{'+ns+'}url');ET.SubElement(e,'{'+ns+'}loc').text=url+'/'+(rel.removesuffix('index.html') if rel.endswith('/index.html') else rel)
else:r.append(ET.Comment(' REVIEW TEMPLATE ONLY: no URL entries until actual HTTPS domain is configured and public pages are approved; do not submit. '))
ET.ElementTree(r).write(root/'sitemap.xml',encoding='utf-8',xml_declaration=True)
(root/'config/site.js').write_text('/* Generated public configuration; no private secrets. */\nwindow.NEET_SITE='+json.dumps(cfg,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')+';\n',encoding='utf-8')
print('SEO configured:',url or '(domain not set)','public indexable pages:',len(static) if public else 0,'live AdSense script:',ads)
