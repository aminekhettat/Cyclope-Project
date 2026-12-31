import csv,pcbnew as k
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
b=k.BOARD()
def area(text):
 t=k.PCB_TEXT(b)
 t.SetText(text)
 t.SetTextSize(k.VECTOR2I_MM(1,1))
 t.SetTextThickness(k.FromMM(.15))
 rect=t.GetBoundingBox()
 return round(k.ToMM(rect.GetWidth())*k.ToMM(rect.GetHeight()),4)
with open('reperes.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['Variante','Repère imprimé','Type','Cadre_mm2'])
 for var in ['U81 transféré','SYS conservé']:
  labels=[(i['Repère'],'Composant') for i in read('projections.csv') if i['Variante']==var]
  labels.extend([('R33','Option service'),('C57','Option filtre')])
  labels.extend((i['Repère schéma et PCB'],'Test') for i in read('../53-integration/plan-sondes.csv'))
  ids=set(r for r,_ in labels)
  assert len(ids)==len(labels)
  assert all(t['Repère'] in ids for t in read('serigraphie.csv'))
  labels.extend((s,'Produit') for s in ('BLIND SYSTEMS','Cyclope GEN3','REV P1H'))
  total=0
  for s,kind in labels:
   total+=area(s)
   w.writerow([var,s,kind,area(s)])
  print(var,len(ids),round(total,2),round(total*100/(42*19*2),1))
