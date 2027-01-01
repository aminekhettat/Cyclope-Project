"""Reprendre le banc RC en réduisant à zéro les commutations vidéo pendant l’ACK."""
from pathlib import Path
import sys,os,csv
sys.path.insert(0,str(Path('../184-fronts').resolve()))
import rc
root=Path.cwd()
os.chdir('../174-horloge')
sys.path.insert(0,str(Path.cwd()))
import modele174 as m
cl,scale,tx=map(int,sys.argv[1:])
r=float(m.read('../182-couloir/AL1-0.02.csv')[0]['R_mOhm'])/1000
m.new['AL1','io']=r
a,b,pull,r95=m.courants(20,0,0,cl,'ACK')
assert sum(b.values())==sum(a[k] for k in ('U95','U96','U97'))==0
repos=m.point(a,b,{'R39':pull['R39']},r95,False,tx)
actif=m.point(a,b,pull,r95,True,tx)
os.chdir(root)
static=1e6*(actif[6]-2.705)-40000*actif[13]
seen=[]
for s in rc.lines:
 name=s[0]
 if name in ('Bbuck','Bpack'):
  j=int(name=='Bbuck')
  s[3]=f'I={repos[j]}+V(ctl)*({actif[j]-repos[j]})'
 elif name in ['I'+side+u for u in ('U95','U96','U97') for side in 'ab']:s[3]='0'
 elif name=='Iesp':s[3]=str(.355 if tx else .095)
 elif name=='IaU161':s[4]=str((a['U161']-r95)*50/3)
 else:continue
 seen.append(name)
assert len(seen)==10
v=rc.sim(.175+1.1965*r,.125,scale/100)
row=[cl,scale,tx,static,*[(v[i]-2.705)*1e6 for i in (1,2,4,10)],min(v[5:10])]
print(row)
m.emit(f'Silence-{cl}-{scale}-{tx}','Charge_pF C_pct TX Statique_uV Bref_uV Long_uV Min_uV Moyenne_uV Logique_min_V',[row])
