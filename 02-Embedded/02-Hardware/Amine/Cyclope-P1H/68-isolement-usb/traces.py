"""Contrôle d'un retrait USB unique en régime alimenté. Temps en secondes, tensions en volts."""
import csv,math,sys
def verifier(rows,incertitude_v,incertitude_s):
 if not (0<=incertitude_v<.1 and 0<=incertitude_s<.0001):
  raise ValueError('Incertitudes hors domaine')
 points=[]
 for row in rows:
  p=tuple(float(row[k]) for k in ('t_s','contact','TP10','TP11','TP31','V33'))
  if not all(map(math.isfinite,p)) or p[1] not in (0,1):raise ValueError('Mesure invalide')
  if points and not 0<p[0]-points[-1][0]<=5.001e-6:raise ValueError('Échantillonnage invalide')
  points.append(p)
 if not points or points[0][1]!=1 or points[-1][1]!=0:raise ValueError('Retrait absent')
 n=next(i for i,p in enumerate(points) if not p[1])
 if any(p[1] for p in points[n:]):raise ValueError('Plusieurs transitions')
 start=points[n-1][0]
 if start-points[0][0]<.0001 or points[-1][0]-start<.005:raise ValueError('Capture trop courte')
 e=incertitude_v
 if any(not (3.094+e<=v<=3.465-e) for t,c,u,w,y,v in points):raise ValueError('V33 hors domaine')
 if any(u-e<4.75 or y-e<.75*(v+e) for t,c,u,w,y,v in points[:n]):raise ValueError('État initial non valide')
 # Dernier niveau indéterminé ou haut, puis premier bas durable. Prendre le dernier
 # contact fermé comme borne précoce et majorer les erreurs des deux horodatages.
 last=max(i for i,(_,_,_,_,y,v) in enumerate(points) if y+e>.25*(v-e))
 if last==len(points)-1:return 'ECHEC',None
 bound=points[last+1][0]-start+2*incertitude_s
 return ('PASSE' if bound<.003 else 'ECHEC'),bound
if __name__=='__main__':
 with open(sys.argv[1]) as f:
  verdict,delay=verifier(csv.DictReader(f,delimiter=';'),float(sys.argv[2]),float(sys.argv[3]))
 print(verdict,delay)
 sys.exit(int(verdict!='PASSE'))
