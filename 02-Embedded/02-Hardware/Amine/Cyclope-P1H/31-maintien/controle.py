from pathlib import Path
import csv,re,sys
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def read(n,c):
 log=Path(n+'H31.log').read_text()
 if n=='inverse':
  assert log.count('Gmin stepping succeeded')==log.count('Direct Newton iteration failed')
  log=log.replace('Direct Newton iteration failed to find operating point.', '')
 assert 'Total elapsed time' in log and not re.search('error:|failed|not found|singular matrix',log,re.I)
 x=lire(n+'H31',c)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=x[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(x)
 return x
def review(a,key):
 for n in sorted(set(int(x[key]) for x in a)):
  for fall in sorted(set(float(x['fall']) for x in a)):
   g=[x for x in a if int(x[key])==n and float(x['fall'])==fall]
   print(key,n,fall,'sur',len(g),'EN>1,07, EN>1,07 à +1ms, EN max, clamp µA, excès 4A max',*[sum(x[k]>1.07 for x in g) for k in ('peak','later')],round(max(x['peak'] for x in g),4),round(max(x['clamp'] for x in g)*1e6,2),round(max(x['beyond'] for x in g),4))
review(read('coupure',144),'mask')
b=read('delai',96)
for r in sorted(set(float(x['run']) for x in b)):
 g=[x for x in b if float(x['run'])==r]
 print('marche',r,'sur',len(g),'armés, maintenus, min/max ms, min VALID et EN à 10ms',sum(x['armed']>2 for x in g),sum(x['reserve']>=1.2 for x in g),*[round(f(x[k] for x in g)*m,4) for f,k,m in [(min,'duration',1e3),(max,'duration',1e3),(min,'validmin',1),(min,'reserve',1)]])
review(read('serie',216),'mode')
m=read('marge',108)
for sys in [3.16,3.7,4.8]:
 for vf in [.35,.6,.9]:
  g=[r for r in m if float(r['sys'])==sys and float(r['drop'])==vf]
  assert len(g)==12
  print('SYS, VF, EN min, nb < 1,2, nb < 1,03 et charge µA max',sys,vf,round(min(r['reserve'] for r in g),4),sum(r['reserve']<1.2 for r in g),sum(r['reserve']<1.03 for r in g),round(max(r['load'] for r in g)*1e6,2))
u=read('usb',72)
for c in range(3):
 for ghost in (0,.31,1.5,2.5):
  g=[r for r in u if int(r['condition'])==c and float(r['ghost'])==ghost and float(r['hold'])>=.14]
  assert len(g)==4
  print('défaut, résidu, max EN, nombre >1,07',c,ghost,round(max(r['peak'] for r in g),4),sum(r['peak']>1.07 for r in g))
a=read('inverse',108)
print('diode amont EN min, nb <1,2, max EN bas',min(x['reserve'] for x in a),sum(x['reserve']<1.2 for x in a),max(x['low'] for x in a))
f=read('front',48)
for c in sorted(set(float(x['bypass']) for x in f)):
 g=[x for x in f if float(x['bypass'])==c]
 print('Cen, EN min/max au relâchement, nb >1,07',c,min(r['peak'] for r in g),max(r['peak'] for r in g),sum(r['peak']>1.07 for r in g))
a=read('residu',216)
for c in sorted(set(float(x['bypass']) for x in a)):
 g=[x for x in a if float(x['bypass'])==c]
 print('Cen, nb >1,07, EN max à chaque reprise',c,sum(r['peak']>1.07 for r in g),*[round(max(r['peak'] for r in g if float(r['waitoff'])==w),4) for w in sorted(set(float(x['waitoff']) for x in g))])
m=read('schottky',144)
for vf in [.15,.28,.37,.5]:
 g=[r for r in m if float(r['drop'])==vf]
 print('E Vf, EN min, nb <1,2',vf,min(x['reserve'] for x in g),sum(x['reserve']<1.2 for x in g))
m=read('fuite',108)
for ir in sorted(set(float(x['ir']) for x in m)):
 g=[x for x in m if float(x['ir'])==ir]
 print('IR nA, EN haut min et bas max, anode max',ir*1e9,*[round(f(r[k] for r in g),5) for f,k in [(min,'high'),(max,'after'),(max,'phantom')]])
m=read('retour',216)
for vf in (.12,.28,.37):
 g=[r for r in m if float(r['vf'])==vf]
 print('E reprise Vf, EN max, >0,4, >1,07',vf,max(r['peak'] for r in g),sum(r['peak']>.4 for r in g),sum(r['peak']>1.07 for r in g))
m=read('reveil',144)
for c in range(3):
 for ghost in (0,.31,1.5,2.5):
  g=[r for r in m if int(r['condition'])==c and float(r['ghost'])==ghost]
  assert len(g)==12
  print('E SAFE, défaut, résidu, max EN, nombre >1,07',c,ghost,round(max(r['peak'] for r in g),4),sum(r['peak']>1.07 for r in g))
