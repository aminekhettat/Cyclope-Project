"""Étude plane des obstacles aux pointes et des rectangles de texte, sans écriture sur la carte."""
from pathlib import Path
import math, csv, pcbnew as k
b=k.LoadBoard('../../Cyclope-P1E/Dossier/P1A.kicad_pcb')
def box(rect):return [k.ToMM(i) for i in [rect.GetLeft(),rect.GetTop(),rect.GetRight(),rect.GetBottom()]]
def dist(x,y,rect):
 l,t,r,d=rect
 return math.hypot(max(l-x,x-r,0),max(t-y,y-d,0))
def write(name,data):
 with open(name,'w') as f:csv.writer(f,delimiter=';',lineterminator='\n').writerows(data)
obs={True:[],False:[]}
fps=list(b.GetFootprints())
for f in fps:
 if not f.GetReference().startswith('TP'):
  obs[f.IsFlipped()].append((f.GetReference(),box(f.GetBoundingBox(False,False))))
for f in fps:
 for pad in f.Pads():
  for face in (True,False):
   if pad.IsOnLayer(k.B_Cu if face else k.F_Cu):
    obs[face].append((f.GetReference()+'.'+pad.GetNumber(),box(pad.GetBoundingBox())))
points=[['Repère','Signal','Obstacle','Distance axe_mm','Marge pointe 0,5_mm','Marge corps 1,3_mm','Diagnostic']]
for f in sorted(fps,key=lambda x:x.GetReference()):
 ref=f.GetReference()
 if not ref.startswith('TP'):continue
 pad=list(f.Pads())[0]
 x,y=k.ToMM(pad.GetPosition().x),k.ToMM(pad.GetPosition().y)
 d,r=min((dist(x,y,rect),name) for name,rect in obs[f.IsFlipped()] if name.split('.')[0]!=ref)
 tip=k.ToMM(min(pad.GetSize().x,pad.GetSize().y))/2-.25-.15
 body=d-.65-.15
 points.append([ref,f.GetValue(),r,round(d,4),round(tip,4),round(body,4),'Revoir' if min(tip,body)<0 else 'Projection uniquement'])
write('acces.csv',points)
print('Conflits potentiels pointe',sum(i[-1]=='Revoir' for i in points))
def dims(s):
 t=k.PCB_TEXT(b)
 t.SetText(s)
 t.SetTextSize(k.VECTOR2I_MM(1,1))
 t.SetTextThickness(k.FromMM(.15))
 rect=t.GetBoundingBox()
 return k.ToMM(rect.GetWidth()),k.ToMM(rect.GetHeight())
labels=[['Catégorie','Texte','Largeur_mm','Hauteur_mm','Surface_mm2']]
def add(cat,s):
 w,h=dims(s)
 labels.append([cat,s,round(w,4),round(h,4),round(w*h,4)])
for r in csv.DictReader(open('../51-interruption/pieces.csv'),delimiter=';'):
 if r['Piste']=='IRQ_PWROK':add('Composant',r['Repère'])
for row in points[1:]:
 add('Point',row[0])
 add('Signal',row[1])
for s in ('BLIND SYSTEMS','Cyclope GEN3','REV P1H'):add('Produit',s)
write('textes.csv',labels)
for cat in ('Composant','Point','Signal','Produit'):
 rows=[i for i in labels[1:] if i[0]==cat]
 print(cat,len(rows),round(sum(i[-1] for i in rows),2))
existing={r[0] for r in points[1:]}
planned={}
for r in csv.DictReader(open('instrumentation.csv'),delimiter=';'):
 names=r['Repère ou accès'].split()
 if not names[0].startswith('TP'):continue
 signals=r['Signal'].split()
 assert len(names)==len(signals)
 for name,signal in zip(names,signals):
  assert name not in planned
  planned[name]=signal
assert existing<=planned.keys()
assert len(planned)==30
for r in points[1:]:
 assert planned[r[0]]=={'SDA':'PMIC_SDA','SCK':'PMIC_SCL'}.get(r[1],r[1])
target=[r for r in labels[:1]+labels[1:] if r[0] not in ('Point','Signal')]
for name,signal in planned.items():
 for cat,s in [('Point',name),('Signal',signal)]:
  w,h=dims(s)
  target.append([cat,s,round(w,4),round(h,4),round(w*h,4)])
write('textes-cible.csv',target)
total=sum(r[-1] for r in target[1:])
print('Cible étudiée',len(planned),'points',round(total,2),'mm2 de cadres soit',round(100*total/(42*19*2),1),'% du brut double face')
short={
'UART_RX':'RX','UART_TX':'TX','ESP_EN':'EN','PWRON':'PON','BTN2':'B2','BTN3':'B3',
'PMIC_SDA':'SDA','PMIC_SCL':'SCL','LED_CMD':'LED','PWROK':'POK','V33_EN':'EN33',
'CAM_IO_PRE':'IOIN','CAM_A_PRE':'AIN','CAM_D_IN':'DIN','BAT_TS':'TSB','SKIN_TS':'TSP',
'THERM_INHIBIT':'TINH'}
alias={s:short.get(s,s) for s in set(planned.values())}
assert len(set(alias.values()))==len(alias)
text=[['Repère','Signal','Nom court','Inscription','Surface_mm2']]
base=sum(r[-1] for r in target[1:] if r[0] in ('Composant','Produit'))
for name,signal in planned.items():
 s=name+' '+alias[signal]
 w,h=dims(s)
 text.append([name,signal,alias[signal],s,round(w*h,4)])
write('legende.csv',text)
compact=base+sum(r[-1] for r in text[1:])
print('Option courte',round(compact,2),'mm2 soit',round(100*compact/(42*19*2),1),'% du brut double face')
