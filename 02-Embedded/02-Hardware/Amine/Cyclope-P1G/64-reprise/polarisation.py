"""Diagnostic IN12 sur un palier déjà sélectionné. Ne valide aucun appareil."""
import csv,math,sys
from pathlib import Path
from hashlib import sha256
champs='t_ms VBUS_V BAT_V CE_V TS_V'.split()
def analyser(lignes,r,dr,sonde,dsonde,dv):
 def exige(ok,msg):
  if not ok:raise ValueError(msg)
 exige(all(math.isfinite(x) for x in (r,dr,sonde,dsonde,dv)) and r>dr>=0 and sonde>dsonde>=0 and dv>0,'Incertitudes ou résistances invalides')
 bas=[];haut=[];temps=[]
 for ligne in lignes:
  exige(set(ligne)==set(champs),'Colonnes incorrectes')
  t,v,b,c,s=map(lambda k:float(ligne[k]),champs)
  exige(all(math.isfinite(x) for x in (t,v,b,c,s)),'Mesure non finie')
  exige(not temps or 0<t-temps[-1]<=.100001,'Temps non croissant ou trou > 100 µs')
  exige(v-dv>=4.35 and v+dv<=5.25 and 2.5<=b-dv and b+dv<=4.2 and v-dv>b+dv+.130,'Hors domaine du protocole')
  exige(c-dv>=1.4 and c+dv<=6,'CE haut non établi')
  exige(-dv<=s<=v+dv,'TS incohérent')
  temps.append(t)
  bas.append(1e6*max(0,s-dv)*(1/(r+dr)+1/(sonde+dsonde)))
  haut.append(1e6*(s+dv)*(1/(r-dr)+1/(sonde-dsonde)))
 exige(len(temps)>=101 and temps[-1]-temps[0]>=9.999999,'Palier inférieur à 10 ms')
 if min(bas)>=72 and max(haut)<=78:etat='compatible'
 elif max(haut)<72 or min(bas)>78:etat='hors plage'
 else:etat='indéterminé'
 return etat,min(bas),max(haut)
if __name__=='__main__':
 if len(sys.argv)!=7:sys.exit('python3 polarisation.py capture.csv R dR Rsonde dRsonde dV')
 p=Path(sys.argv[1])
 with p.open(encoding='utf-8-sig') as f:
  etat,mini,maxi=analyser(csv.DictReader(f,delimiter=';'),*map(float,sys.argv[2:]))
 print(p.name,sha256(p.read_bytes()).hexdigest())
 print('Paramètres en Ω et V',*sys.argv[2:])
 print(f'Courant apparent {mini:.3f} à {maxi:.3f} µA • {etat}')
 sys.exit(0 if etat=='compatible' else 1)
