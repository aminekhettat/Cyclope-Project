"""Contrôle d’une fenêtre de fonctionnement établi à la caméra, distinct du démarrage."""
import csv,math,json,sys
cols='t_s TP14 TP15 TP16 P11 P4 P10 P15 P2 I_IO_A I_A_A I_D_A'.split()
limits=[('IO',2.7,3),('A',2.6,3),('D',1.425,1.575)]
def check(rows,uncertainty):
 if not math.isfinite(uncertainty) or uncertainty<0:raise ValueError('Incertitude absolue par canal invalide')
 prev=None
 count=0
 up=down=None
 loaded=released=False
 m={k:dict(min_V=math.inf,max_V=-math.inf,bord_min_V=math.inf,bord_max_V=-math.inf,defauts=0,invisibles=0) for k,*_ in limits}
 for r in rows:
  if list(r)!=cols:raise ValueError('Colonnes absentes, en double, supplémentaires ou désordonnées')
  t,*v=map(float,r.values())
  if not all(map(math.isfinite,[t,*v])):raise ValueError('Échantillon non fini')
  if prev is None:start=t
  elif not 0<t-prev<=5.001e-9:raise ValueError('Base de temps discontinue ou non croissante')
  prev=t
  count+=1
  io,a,d=v[-3:]
  # Couverture simultanée. Ne conclut rien sur la vitesse des fronts.
  if io>=.0128 and a>=.035 and d>=.08:
   if up is None:up=t
   if t-up>=5e-6:loaded=True
  else:up=None
  if count==1 and max(io,a,d)>.002:raise ValueError('Repos initial absent')
  if loaded and max(io,a,d)<=.002:
   if down is None:down=t
   if t-down>=2.5e-6:released=True
  else:down=None
  for j,(k,lo,hi) in enumerate(limits):
   x=m[k]
   board=v[j]
   sensor=v[3+j]-v[7 if j==1 else 6]
   if sensor<x['min_V']:x.update(min_V=sensor,t_min_s=t)
   if sensor>x['max_V']:x.update(max_V=sensor,t_max_s=t)
   x['bord_min_V']=min(x['bord_min_V'],board)
   x['bord_max_V']=max(x['bord_max_V'],board)
   if sensor-2*uncertainty<lo or sensor+2*uncertainty>hi:
    x['defauts']+=1
    x['invisibles']+=int(lo+uncertainty<=board<=hi-uncertainty)
 if not count or prev-start<11.999e-6 or not released:raise ValueError('Fenêtre, charge ou relâchement insuffisants')
 return m
if __name__=='__main__':
 with open(sys.argv[1],encoding='utf-8-sig',newline='') as f:
  reader=csv.DictReader(f,delimiter=';')
  if reader.fieldnames!=cols:raise ValueError('En-tête incorrect')
  m=check(reader,float(sys.argv[2]))
 print(json.dumps(m,indent=2,ensure_ascii=False))
 sys.exit(int(any(x['defauts'] for x in m.values())))
