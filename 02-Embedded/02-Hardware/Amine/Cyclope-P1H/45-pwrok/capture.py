"""Contrôle d'une fenêtre OFF uniquement. CSV SI, zéro commun, sondes synchronisées."""
import csv,math,sys,json
def verifier(lignes,dt_max=1e-8):
 noms='t VBUS SYS PWROK EN V33 CHIP_PU IO A D'.split()
 limites=dict(EN=.4,V33=.1,CHIP_PU=.1,IO=.1,A=.1,D=.1)
 pics={k:(-math.inf,None) for k in noms[1:]}
 last=None
 dt=0
 seq=[]
 for n,row in enumerate(lignes,1):
  if set(row)!=set(noms):raise ValueError('Colonnes manquantes ou surnuméraires')
  data={k:float(row[k]) for k in noms}
  if not all(map(math.isfinite,data.values())):raise ValueError('Valeur non finie')
  t=data['t']
  if last is not None:
   if t<=last:raise ValueError('Temps non croissant')
   dt=max(dt,t-last)
  last=t
  for k in pics:
   if data[k]>pics[k][0]:pics[k]=(data[k],t)
  u=data['VBUS']
  etat=0 if u<=.8 else 1 if u>=4.75 else None
  if etat is not None and (not seq or seq[-1][0]!=etat):seq.append((etat,t))
 if last is None or n<2:raise ValueError('Capture vide ou trop courte')
 alertes=[k for k in limites if pics[k][0]>=limites[k]]
 if pics['EN'][0]>=1.07:alertes.append('EN démarrage possible')
 if pics['EN'][0]>=1.13:alertes.append('EN seuil haut atteint')
 if dt>dt_max*(1+1e-8):alertes.append('Échantillonnage insuffisant')
 if [s for s,t in seq][:4]!=[0,1,0,1]:alertes.append('Deux branchements non établis')
 return dict(pics_V_et_s=pics,pas_max_s=dt,VBUS=seq,alertes=alertes)
if __name__=='__main__':
 with open(sys.argv[1],encoding='utf-8-sig') as f:
  r=verifier(csv.DictReader(f,delimiter=';'))
 print(json.dumps(r,ensure_ascii=False,indent=2))
 sys.exit(int(bool(r['alertes'])))
