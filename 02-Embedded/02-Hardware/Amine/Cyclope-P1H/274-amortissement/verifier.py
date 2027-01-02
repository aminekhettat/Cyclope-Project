"""Concordance des modèles passifs et bilan des deux maillages."""
from pathlib import Path
import hashlib,csv,re
from modele import read,save
net=Path('Cuivre.cir').read_bytes()
log=Path('Cuivre.txt').read_text()
assert log.splitlines()[0]==hashlib.sha256(net).hexdigest() and 'Total elapsed time:' in log
raw=dict(re.findall(r'^pic(\d+): .*?=([-+0-9.eE]+)',log,re.M))
cases=read('Paires.csv')
assert len(cases)==len(raw)==len(read('Energie.csv'))==9
results=[]
for r in cases:
 i=r['Id'];expect=float(r['Complet_V']);actual=float(raw[i])
 results.append([i,r['Carte'],expect,actual,1000*(actual-expect)])
save('Verification','Id Carte Calcul_V LTspice_V Delta_mV',results)
print('Delta max mV',max(abs(r[-1]) for r in results))
assert max(abs(r[-1]) for r in results)<1
summary=[]
for n,size,tag in [('Decalage',180,'Front_ns'),('Demarrage',72,'Descente_ns')]:
 rows=read(n+'.csv')
 assert len(rows)==size
 for k in ('H227','V1','V2'):
  for tr in sorted(set(r[tag] for r in rows)):
   def sel(mesh):return {r['Cport_pF']:r for r in rows if r['Carte']==k and r[tag]==tr and r['Maille']==mesh}
   a=sel('fin');b=sel('large')
   assert set(a)==set(b) and len(a)==size//12
   worst=max(a,key=lambda c:float(a[c]['Max_V']))
   maximum=float(a[worst]['Max_V'])
   summary.append([n,k,tr,len(a),max(float(r['H273_V']) for r in a.values()),maximum,worst,
      1000*(5.5-maximum),1000*(6-maximum),max(abs(float(a[c]['Max_V'])-float(b[c]['Max_V']))*1e3 for c in a),
      min(float(r['Gain_mV']) for r in a.values()),sum(float(r['Max_V'])>6 for r in a.values())])
save('Synthese','Cas Carte Front_ns Nb H273_max_V Max_V Critique_pF Marge55_mV Marge60_mV Ecart_mailles_mV Gain_min_mV N_sup6',summary)
