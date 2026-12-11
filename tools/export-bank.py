from pathlib import Path
import argparse,json
from banklib import load
p=argparse.ArgumentParser(description='Export original installed records as JSON for academic audit.');p.add_argument('output',type=Path);a=p.parse_args();root=Path(__file__).resolve().parents[1];qs,refs,summary,slots=load(root)
with a.output.open('w',encoding='utf-8') as f:json.dump({'metadata':{'purpose':'Review drafts; approval pending','count':len(qs),'packs':summary},'questions':qs},f,ensure_ascii=False,indent=2)
print('Exported',len(qs),'question records to',a.output)
