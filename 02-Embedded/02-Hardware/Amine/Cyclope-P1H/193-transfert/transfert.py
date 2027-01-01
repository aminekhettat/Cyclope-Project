"""Étude de défaut résistif IN–OUT. Ne remplace pas un modèle de défaillance du silicium."""
from itertools import product
import math,csv
def lire(path):
 with open(path) as f:return list(csv.DictReader(f,delimiter=';'))
def ecrire(path,entete,lignes):
 with open(path,'w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(entete.split());w.writerows(lignes)
bom={r['Repere']:r['Valeur'] for r in lire('../154-chgled/BOM.csv')}
nets={(r['Ref'],r['Pad']):r['Net'] for r in lire('../154-chgled/connexions.csv')}
for ref,rail,val in [('C155','VIN_D','1u'),('C156','DVDD','1u'),('C18','DVDD','100n')]:
 assert bom[ref]==val and nets[ref,'1']==rail and nets[ref,'2']=='GND'
assert nets['U153','1']=='VIN_D' and nets['U153','5']=='DVDD'
ri={r['Net']:float(r['R20_mOhm_182'])/1000 for r in lire('../187-bilan/Comparaison.csv') if r['Port']=='coeur'}
assert set(ri)=={'V33','GND','DVDD','VIN_D'}
# Circuit isolé sans débit externe. R en ohm, C en µF, t en µs.
rows=[]
for vi,vo,ci,co,cm,r in product((2.60,2.89,3.11),(0.,1.425,1.5,1.53),(.47,1.),(.55,1.1),(0.,1.,4.7),(1.,10.,100.)):
 c=co+cm
 final=(ci*vi+c*vo)/(ci+c)
 tau=r*ci*c/(ci+c)
 def tension(t):return final+(vo-final)*math.exp(-t/tau)
 def franchit(seuil):
  if final<=seuil:return None
  d=-tau*math.log1p(-(seuil-vo)/(final-vo))
  assert abs(tension(d)-seuil)<1e-10
  return d
 perte=(ci*vi*vi+c*vo*vo-(ci+c)*final**2)/2
 assert abs(perte-.5*ci*c/(ci+c)*(vi-vo)**2)<1e-10
 rows.append([vi,vo,ci,co,cm,r,final,tau,perte,franchit(1.575),tension(1),tension(250)])
assert len(rows)==432
ecrire('Partage.csv','Vin_V DV_initiale_V C155_uF Ccarte_uF Cmodule_uF Rdef_ohm Vfinal_V Tau_us Dissipation_uJ t1575_us V1us V250us',rows)
for vo in (0.,1.425,1.5,1.53):
 s=[r for r in rows if r[1]==vo];d=[r[9] for r in s if r[9] is not None]
 print(vo,len(s),len(d),min(d,default=None),max(d,default=None))
# Source maintenue, calcul DC à courant imposé. VF typ et max au point publié à 25 °C.
table=[]
for v,(ma,typ,maximum),r in product((3.094,3.3,3.398),[(.1,.130,.190),(1,.190,.250),(10,.255,.300),(100,.355,.410)],(.1,1.,10.)):
 i=ma/1000
 rc=sum(ri.values())*(1+.00393*5)
 # Liaison symétrique de 40 mΩ à 25 °C. Autres courants nuls.
 vmin=v-maximum-i*(rc+.040+r)
 vtyp=v-typ-i*(rc+.040+r)
 table.append([v,ma,typ,maximum,r,rc,vmin,vtyp,vmin>1.575,vmin>3.0])
assert len(table)==36
ecrire('Maintien.csv','V33_V Charge_mA VFtyp_V VFmax_V Rdef_ohm Rcu25_ohm DV_VFmax_V DV_VFtyp_V Depasse_service_VFmax Depasse_absolu_VFmax',table)
print('DC',sum(t[-2] for t in table),sum(t[-1] for t in table))
