from pathlib import Path
import csv,sys,re
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def get(n,count):
 log=Path(n+'H48.log').read_text()
 assert 'Total elapsed time' in log and not re.search('error:|failed|not found|singular matrix',log,re.I)
 x=lire(n+'H48',count)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=x[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(x)
 return x
a=get('veille',144)
for mode in range(3):
 for prof in range(4):
  z=[r for r in a if int(r['mode'])==mode and int(r['profil'])==prof]
  assert len(z)==12
  print('veille',mode,prof,*[round(op(r[k] for r in z)*scale,4) for k,scale in [('micro',1e6),('pont',1e6),('tension',1)] for op in [min,max]])
a=get('rails',840)
for r in a:
 k=int(r['coin'])
 assert abs(r['sysv']-(float(r['vb'])-[.09,.3,.53][k//8]*(1.2 if k%8>3 else .3)))<1e-5
 t=float(r['temp'].strip('°'))
 assert abs(r['l_v']-((1.5225 if k%2 else 1.4775)-(.25*.08 if k%8>3 else .08*.064)*(1+.00393*(t-25))))<1e-5
for source in (0,1):
 z=[r for r in a if int(r['coin'])//2%2==source]
 for k,lo,hi in [('io_v',2.7,3),('a_v',2.6,3),('d_v',1.425,1.575),('l_v',1.425,1.575),('fet50',1.425,1.575)]:
  print('rails',source,k,len(z),min(r[k] for r in z),max(r[k] for r in z),sum(not lo<=r[k]<=hi for r in z))
 print('hors domaine',sum(r['sysv']<2.6 for r in z) if not source else 0)
a=get('retour',27)
for r in a:
 if int(r['etat'])==0:print('direct',r['temp'],r['rail'],*[round(r[k],4) for k in ['simple','paire','diode']])
for etat in (1,2):
 z=[r for r in a if int(r['etat'])==etat]
 print('retours mA',etat,*[round(max(r[k] for r in z)*1000,6) for k in ('retour1','retour2','retour3')])
for r in get('plateau',6):print('TI',*[round(float(x),6) for x in list(r.values())[1:]])
for r in get('coupure',9):print('sw',r['supply'],r['rl'],round(r['apres'],6),round(r['idle'],6))
for r in get('ldo',12):print('ldo',r['scen'],r['co'],r['charge'],*[round(r[k],6) for k in ('onv','offv','back','rev')])
a=get('amont',36)
for angle in range(3):
 z=[r for r in a if int(r['angle'])==angle]
 print('amont',angle,sum(r['back']>.3 for r in z),*[round(max(r[k] for r in z),6) for k in ('back','offv','ret','peak','vf')])
for r in get('sequence',3):print('sequence',*[round(float(x),7) for x in list(r.values())[1:]])
a=get('rampe',12)
for i in range(4):
 z=[r for r in a if int(r['variant'])==i]
 assert len(z)==3
 print('rampe',i,*[round(max(r[k] for r in z),7) for k in ['pic_io','pic_a','pic_reel','energie','t_io','t_a']],round(min(r['plateau_io'] for r in z),5))
 assert all(r['t_io']<r['t_a']<r['t_d']<r['d_off']<r['a_off']<r['io_off'] for r in z)
def rows(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def cnt(n,p):return sum(p(r) for r in rows(n))
assert cnt('rails',lambda r: float(r['d_v'])<1.425)==210
assert cnt('rails',lambda r: float(r['l_v'])<1.425)==0
assert cnt('rails',lambda r: int(r['coin'])%4>=2 and float(r['io_v'])<2.7)==0
assert cnt('ldo',lambda r: float(r['back'])>.3)==5
assert cnt('amont',lambda r: float(r['back'])>.3)==0
assert cnt('retour',lambda r: int(r['etat'])==0 and float(r['diode'])<[2.7,2.6,1.425][int(r['rail'])])==9
assert cnt('veille',lambda r: int(r['mode'])==1 and float(r['micro'])<100e-6)>0
assert sum(len(rows(n)) for n in ('veille','rails','ldo','amont','retour','coupure','plateau','rampe','sequence'))==1089
print('1089 points contrôlés, y compris les échecs attendus')
