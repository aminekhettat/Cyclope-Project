"""Rejeu du point statique le plus faible à 40 mΩ de H217."""
import sys,os
from pathlib import Path
sys.path[:0]=['../184-fronts','../217-epaisseur']
import rc
root=Path.cwd()
os.chdir('../217-epaisseur')
import modele
m=modele.m
os.chdir(root)
rows=[r for r in m.read('../217-epaisseur/Grille.csv') if r['Boucle_mOhm']=='40']
worst=min(rows,key=lambda r:float(r['Garde217_mV']))
assert list(worst.values())[:6]==['24','24','0.5','30','0','ACK']
f,g,cap,step=map(float,sys.argv[1:])
a,b,pull,rr=m.courants(24,24,.5,30,'ACK')
repos=m.point(a,b,{'R39':pull['R39']},rr,False,0)
actif=m.point(a,b,pull,rr,True,0)
rc.lines=[s.split() for s in Path('FrontFin.cir').read_text().splitlines()[1:] if s and not s.startswith('.')]
for s in rc.lines:
 name=s[0]
 if name in ('Bbuck','Bpack'):
  j=int(name=='Bbuck')
  s[3]=f'I={repos[j]}+V(ctl)*({actif[j]-repos[j]})'
 elif name in ['I'+side+u for u in ('U95','U96','U97') for side in 'ab']:s[3]=str((a if name[1]=='a' else b)[name[2:]])
 elif name=='Iesp':s[3]='.095'
 elif name=='IaU161':s[4]=str((a['U161']-rr)*1000/24/3)
 elif name=='I95':s[4]=str(2*rr)
 elif name in ('Rflex','Rret'):s[3]=str((f if name=='Rflex' else g)*m.kf/1000)
rs=float(next(s[3] for s in rc.lines if s[0]=='Rserie'))
v=rc.sim(rs,step,cap,1000/24)
dc=(actif[6]-2.705)*1e6-1000*m.kf*(f*.0128+g*(.0928+pull['R25']))
if f==g==20:assert abs(dc-1000*float(worst['Garde217_mV']))<.001
result=[f,g,cap,step,dc,(v[4]-2.705)*1e6,(v[10]-2.705)*1e6]
print(result)
m.emit(f'Extreme-{f:g}-{g:g}-{cap:g}-{step:g}','Aller_mOhm Retour_mOhm Capacite Pas_ns Continu_uV Minimum_uV Moyenne_uV',[result])
