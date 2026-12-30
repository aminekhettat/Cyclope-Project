"""Injecter les 32 résistances de feuille dans le même banc à inductance imposée."""
import re,csv,sys
from pathlib import Path
with open('resistance.csv') as f: r=list(csv.DictReader(f,delimiter=';'))
assert len(r)==32
deck=Path('retour.cir').read_text().replace('.step param lp list .3n .6n 1n 2n 4n','.param lp=1n\n.step param cas 1 32 1').replace('.step param rd list .25 .65','.param rd=.25').replace('Lg local 0 {lp}', 'Lg local pied {lp}\nRsol pied 0 {table(cas,'+','.join(str(j+1)+','+str(max(1e-8,float(a['mOhm_10um'])/1000)) for j,a in enumerate(r))+')}').replace('.save V(line) V(local)','.save V(line) V(local) V(pied)\n.meas tran cuivre MAX abs(V(pied))').replace('210n 0 5p','210n 0 20p')
if 'extraire' not in sys.argv:
 Path('comparaison.cir').write_text(deck)
else:
 assert Path('comparaison.cir').read_text()==deck
 for name in ['retour','comparaison']:
  s=Path(name+'.log').read_text()
  assert 'Total elapsed time' in s and 'ERROR:' not in s
  steps=re.findall('^\\.step (.*)',s,re.M)
  assert len(steps)==(20 if name=='retour' else 64)
  values={}
  for m in s.split('Measurement: ')[1:]:
   lines=m.splitlines()
   values[lines[0]]=[float(l.split()[1]) for l in lines[2:2+len(steps)]]
  with open(name+'.csv','w') as f:
   w=csv.writer(f,delimiter=';');w.writerow(['Cas','Carte','TVS']+[k+'_V' for k in values])
   for j,case in enumerate(steps):
    a={}
    if name=='comparaison':
     a=r[int(re.search('cas=(\\d+)',case)[1])-1]
     assert abs(values['cuivre'][j]-.03*float(a['mOhm_10um']))<.002
    w.writerow([case,a.get('Carte'),a.get('TVS'),*[v[j] for v in values.values()]])
