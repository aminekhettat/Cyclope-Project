"""Recherche sur la carte H164 sans modification des pistes ni de la commande."""
import sys,os
from pathlib import Path
sys.path.insert(0,str(Path('../184-fronts').resolve()))
import rc
root=Path.cwd()
os.chdir('../174-horloge')
sys.path.insert(0,str(Path.cwd()))
import modele174 as m
r=m.new['AL1','io']
a,b,pull,rr=m.courants(24,24,.5,30,'ACK')
repos=m.point(a,b,{'R39':pull['R39']},rr,False,0)
actif=m.point(a,b,pull,rr,True,0)
os.chdir(root)
ret,sw=map(float,sys.argv[1:])
for s in rc.lines:
 name=s[0]
 if name in ('Bbuck','Bpack'):
  j=int(name=='Bbuck')
  s[3]=f'I={repos[j]}+V(ctl)*({actif[j]-repos[j]})'
 elif name in ['I'+side+u for u in ('U95','U96','U97') for side in 'ab']:s[3]=str((a if name[1]=='a' else b)[name[2:]])
 elif name=='Iesp':s[3]='.095'
 elif name=='IaU161':s[4]=str((a['U161']-rr)*1000/24/3)
 elif name=='I95':s[4]=str(2*rr)
 elif name in ('Rflex','Rret'):s[3]=str(((40-ret) if name=='Rflex' else ret)*m.kf/1000)
rs=r*1.1965+sw/1000
v=rc.sim(rs,1/12,.5,1000/24)
dc=(actif[6]-2.705)*1e6-1000*m.kf*((40-ret)*.0128+ret*(.0928+pull['R25']))+1000*(175-sw)*(.0128+sum(a.values())+sum(pull.values()))
row=[40-ret,ret,sw,rs*1000,dc,(v[4]-2.705)*1e6,(v[10]-2.705)*1e6]
print(row)
m.emit(f'Cas-{ret:g}-{sw:g}','Aller_mOhm Retour_mOhm U151_mOhm Serie_mOhm Continu_uV Minimum_uV Moyenne_uV',[row])
