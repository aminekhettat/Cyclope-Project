"""Reprojection à partir des cotes statiques Blender de H121. Aucun accès à Blender."""
import math,csv,pcbnew as k
from pathlib import Path
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def save(file,rows):
 with open(file,'w') as f:csv.writer(f,delimiter=';',lineterminator='\n').writerows(rows)
env={r['Objet']:[float(r[x]) for x in ('Xmin','Xmax','Ymin','Ymax','Zmin','Zmax')] for r in read('../121-monocarte/Volumes')}
b=k.LoadBoard('../333-angle/Correction/Cyclope.kicad_pcb')
rows=[['Repere','Dos','X','Z','Angle','Xmin','Xmax','Zmin','Zmax']]
fixed={r['Repere']:r for r in read('../121-monocarte/Implantation') if r['Repere'] in ('J1','J2','J3','SW1','SW2','SW3','U4')}
for f in sorted(b.GetFootprints(),key=lambda x:x.GetReference()):
 p=f.GetPosition();q=f.GetBoundingBox(False,False)
 n=f.GetReference()
 row=[n,int(f.GetLayer()!=0),round(p.x/1e6-70,5),round(70-p.y/1e6,5),f.GetOrientationDegrees(),*[round(v,5) for v in (q.GetLeft()/1e6-70,q.GetRight()/1e6-70,70-q.GetBottom()/1e6,70-q.GetTop()/1e6)]]
 if n in fixed:
  ref=fixed[n]
  print(n,row[1:5],flush=True)
  assert all(abs(float(ref[s])-v)<.0001 for s,v in zip(rows[0][1:5],row[1:5])),n
 rows.append(row)
assert len(rows)==167 and set(fixed)<={r[0] for r in rows}
save('Implantation.csv',rows)
def gap(a,b):
 v=[max(a[i]-b[i+1],b[i]-a[i+1]) for i in (0,2,4)]
 return math.hypot(*(max(x,0) for x in v)) if max(v)>=0 else max(v)
C=env['Cavité'];pcb=env['PCB unique']
items=[]
for row in csv.DictReader(open('Implantation.csv'),delimiter=';'):
 r=row['Repere']
 if r in ['J1','J2','J3','U4','SW1','SW2','SW3']:continue
 l,u,v,w=[float(row[s]) for s in ('Xmin','Xmax','Zmin','Zmax')]
 h={'T':.04,'U':1.6,'Q':1.6,'C':1.35,'R':.55,'L':1.2,'D':1.1}[r[0]]
 a=[l,u,*([pcb[3],pcb[3]+h] if int(row['Dos']) else [pcb[2]-h,pcb[2]]),v,w]
 items.append((r,a))
rows=[['Obstacle','Voisin','Jeu_mm']]
for n,a in sorted(env.items()):
 if n.startswith(('CAM1','J2 ','J3 ','Guide J3','Verrou','Aluminium','Retour','102540','Protection','Sonde','U4','Appui','SW','J1')):
  val,r=min((gap(a,b),r) for r,b in items);rows.append([n,r,round(val,5)])
for n,t in [('Guide J3','Verrou ouvert'),('Aluminium','U4 antenne'),('102540','PCB unique'),('102540','Aluminium'),('102540','U4 antenne'),('CAM1 acier','PCB unique'),('Guide J3','SW3')]:
 a,b=[next(v for k,v in env.items() if k.startswith(j)) for j in (n,t)]
 rows.append([n,t,round(gap(a,b),5)])
save('JeuxVolumes.csv',rows)
print('Minimum',min(rows[1:],key=lambda r:r[2]),'Projections en intersection',[r for r in rows[1:] if r[2]<0])
assert len(items)==159
extension=[6.5,37,3.3,4.3,-13.45,-12.55]
clearance=extension[4]-C[4]
print('Jeu nominal vertical décrochement',clearance)
print('Hauteur hors cavité du verrou ouvert',env['Verrou ouvert indicatif'][3]-C[3])
print('Jeu antenne vers paroi',C[5]-env['U4 antenne RFQ'][5])
assert abs(clearance-.60)<1e-8
