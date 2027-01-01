"""Contrôle du cuivre réellement connecté par KiCad, y compris les deux faces."""
import csv,pcbnew as k
b=k.LoadBoard('KiCad/Cyclope.kicad_pcb')
c=b.GetConnectivity()
def pad(ref,pin):
 return b.FindFootprintByReference(ref).FindPadByNumber(str(pin))
def contacts(ref,pin):
 p=pad(ref,pin)
 todo=[p]
 seen=set()
 result=set()
 while todo:
  item=todo.pop()
  key=item.m_Uuid.AsString()
  if key in seen:continue
  seen.add(key)
  assert item.GetNetname()==p.GetNetname()
  if isinstance(item,k.PAD):result.add(item.GetParentFootprint().GetReference()+'.'+item.GetNumber())
  todo.extend(c.GetConnectedPads(item))
  todo.extend(c.GetConnectedTracks(item))
 return result
assert contacts('U4',20)=={'U4.20','R110.2'}
assert contacts('U110',3)=={'U110.3'}
assert {'U4.15','R26.1','R36.2'}<=contacts('U4',15)
assert {'R151.1','U4.32','U301.1'}<=contacts('U301',1)
assert {'C301.1','U301.14'}<=contacts('C301',1)
assert {'C301.2','R163.2','R151.2'}<=contacts('C301',2)
assert contacts("U161",2)=={"U161.2","U601.5","U110.6","R40.1","TP25.1"}
assert contacts("U110",4)=={"U110.4","U601.13"}
assert contacts("U601",12)=={"R163.1","U601.12","U4.31","U111.6","R112.1"}
assert contacts("R112",1)==contacts("U601",12)
assert contacts("TP21",1)=={"TP21.1","D9.1"} and contacts("U1",1)=={"U1.1"}
assert contacts("U1",29)=={"TP28.1","R89.1","U1.29"}
assert contacts("U3",1)=={"U3.1","R85.1","R89.2"}
assert contacts("U56",2)=={"U56.2","R56.1","R85.2"}
assert contacts("U601",3)=={"U601.3","U111.4"}
assert contacts("U601",11)=={"U601.11","R113.2"}
with open('Liaisons.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['Départ','Réseau','Pastilles reliées par pistes et vias hors plans','Repères'])
 for ref,n in [('U601',3),('U601',11),('U1',29),('U3',1),('U56',2),('TP21',1),('U1',1),('U601',12),('R112',1),('U110',4),('U161',2),('U4',20),('U110',3),('U4',15),('U301',1),('C301',1),('C301',2)]:
  a=contacts(ref,n)
  w.writerow([f'{ref}.{n}',pad(ref,n).GetNetname(),len(a),', '.join(sorted(a))])
# Contrôler aussi les réseaux déplacés au voisinage de la nouvelle piste.
assert contacts("U3",5)=={"U3.5","U56.6","U81.3","TP24.1","R11.1"}
for line,res,esp,pmic,tp in [('SDA','R12',24,39,'TP18'),('SCK','R13',25,40,'TP19')]:
 assert contacts('U4',esp)=={f'U4.{esp}',f'U1.{pmic}',res+'.1',tp+'.1'},line
assert contacts("R112",2)=={"R112.2","C112.1","R113.1"}
