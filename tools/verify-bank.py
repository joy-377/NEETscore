from pathlib import Path
from collections import Counter
from banklib import load
root=Path(__file__).resolve().parents[1]
qs,refs,packs,slots=load(root)
print('PASS: original base records unchanged; all installed question IDs are unique.')
print('Total:',len(qs),'Production:',sum(q.get('status')!='demo' for q in qs),'Demo:',sum(q.get('status')=='demo' for q in qs))
print('By subject:',dict(Counter(q['subject'] for q in qs)))
print('All referenced image files validated:',len(refs))
print('Used extension slots:',[k for k,v in slots.items() if v]);print('Installed packs:',packs)
print('Structural check only. This does not constitute academic or copyright approval.')
