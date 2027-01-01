"""Séparer les branches J2.14 et J2.10. Masses supposées non reliées dans le module."""
import sys,os
from pathlib import Path
sys.path.insert(0,str(Path('../184-fronts').resolve()))
import rc
root=Path.cwd()
os.chdir('../174-horloge')
sys.path.insert(0,str(Path.cwd()))
import modele174 as m
ohm,scale=1000,50
forward,back=map(float,sys.argv[1:])
flex=forward+back
r=float(m.read('../182-couloir/AL1-0.02.csv')[0]['R_mOhm'])/1000
m.new['AL1','io']=r
a,b,pull,r95=m.courants(24,24,.5,30,'ACK')
rr=r95*1000/ohm;a['U161']+=rr-r95
repos=m.point(a,b,{'R39':pull['R39']},rr,False,0)
actif=m.point(a,b,pull,rr,True,0)
os.chdir(root)
static=1e6*(actif[6]-2.705)-1000*m.kf*(forward*.0128+back*(.0128+.080+pull["R25"]))
seen=[]
for s in rc.lines:
 name=s[0]
 if name in ('Bbuck','Bpack'):
  j=int(name=='Bbuck')
  s[3]=f'I={repos[j]}+V(ctl)*({actif[j]-repos[j]})'
 elif name in ['I'+side+u for u in ('U95','U96','U97') for side in 'ab']:s[3]=str((a if name[1]=='a' else b)[name[2:]])
 elif name=='Iesp':s[3]='.095'
 elif name=='IaU161':s[4]=str((a['U161']-rr)*1000/24/3)
 elif name=='I95':s[4]=str(2*rr)
 elif name in ('Rflex','Rret'):s[3]=str((forward if name=="Rflex" else back)*m.kf/1000)
 else:continue
 seen.append(name)
assert len(seen)==13
v=rc.sim(.175+1.1965*r,1/12,scale/100,1000/24)
row=[forward,back,flex,static,*[(v[i]-2.705)*1e6 for i in (1,2,4,10)],min(v[5:10])]
print(row)
m.emit(f'J2-{forward:g}-{back:g}','J14_mOhm J10_mOhm Boucle_mOhm Statique_uV Bref_uV Long_uV Min_uV Moyenne_uV Logique_min_V',[row])
