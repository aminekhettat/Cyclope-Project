from pathlib import Path
import csv,re,sys
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def read(n,c):
 log=Path(n+'H30.log').read_text()
 assert 'Total elapsed time' in log and not re.search('error:|failed|not found|singular matrix',log,re.I)
 x=lire(n+'H30',c)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=x[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(x)
 return x
a=read('coord',36)
for i in range(6):
 g=[x for x in a if int(x['test'])==i]
 print(i,'cœur avant min, maxima à la coupure IO/A/D, excès max, retours cœur',*[round(v,5) for v in [min(x['live'] for x in g),*[max(x[k] for x in g) for k in ('io0','a0','d0')],max(x[k] for x in g for k in ('ioex','aex','dex'))]],sum(x['restart']>1.425 for x in g))
b=read('maintien',96)
for c in sorted(set(float(x['cn']) for x in b)):
 g=[x for x in b if float(x['cn'])==c]
 print(c,'ms max montée, min et max maintien, max bas, min haut',*[round(x,6) for x in (1000*max(r['startup'] for r in g),1000*min(r['hold'] for r in g),1000*max(r['stop'] for r in g),max(r['lo'] for r in g),min(r['hi'] for r in g))])
print('relâchement ns/V',*[f(x['slower'] for x in b)*1e9/1.2 for f in (min,max)])
d=read('verrou',288)
for scene in range(12):
 g=[r for r in d if int(r['scene'])==scene]
 print(scene,'sur',len(g),'pré, user, middle, late, camera, closed, new à 4.65',*[sum(r[k]>.5 for r in g) for k in ('pre','user','middle','late','camera','closed','newen')])
q=read('inhibition',72)
for test in range(9):
 g=[r for r in q if int(r['test'])==test]
 print(test,'pré max, haut min, reset min, arrêt max, grille mA max, courant arrêt mA max',*[round(f(r[k] for r in g)*m,5) for k,f,m in [('pre',max,1),('start',min,1),('afterreset',min,1),('off',max,1),('gatepeak',max,1e3),('current',max,1e3)]])
p=read('reprise',160)
for c in sorted(set(float(x['cn']) for x in p)):
 g=[x for x in p if float(x['cn'])==c]
 print(c,'V max en reprise de 0,1 à 200 ms',*[round(max(r['peak'] for r in g if float(r['waitoff'])==w),4) for w in sorted(set(float(x['waitoff']) for x in g))])
q=read('grille',72)
for test in range(9):
 g=[r for r in q if int(r['test'])==test]
 print('1k',test,'pré max, haut min, reset min, arrêt max, grille mA max, courant arrêt mA max',*[round(f(r[k] for r in g)*m,5) for k,f,m in [('pre',max,1),('start',min,1),('afterreset',min,1),('off',max,1),('gatepeak',max,1e3),('current',max,1e3)]])
a=read('local',16)
for i in range(4):
 g=[x for x in a if int(x['test'])==i]
 print('local',i,'max IO/A/D avant, max excès locaux',*[round(max(x[k] for x in g),5) for k in ('leftio','leftana','leftcore','localio','localana','localcore')])
