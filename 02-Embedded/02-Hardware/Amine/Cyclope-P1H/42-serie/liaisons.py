"""Étudier deux graphes autorisés par la même netlist. Le PCB n'est pas routé."""
from xml.etree import ElementTree as ET
import csv
root=ET.parse('nets.xml')
def pins(net):
 return {p.get('ref')+'.'+p.get('pin') for n in root.findall('.//net') if n.get('name')=='/'+net for p in n.findall('node')}
poles=['U81.16','U81.17','U81.18']
a,b='R89.2','R416.1'
assert pins('BRIDE')=={a,b,*poles}
assert pins('EN')=={'R416.2','R85.1','J0.5','C411.1'}
def propagation(edges):
 s={b}
 for _ in edges:
  for i,j in edges:
   if i in s or j in s:s.update([i,j])
 return s
with open('ruptures.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['graphe','rupture','source_connectee','sorties_connectees','danger_sans_aucun_drain'])
 for name,edges in [('branche',[(a,'jonction'),('jonction',b),('jonction',poles[0]),*zip(poles,poles[1:])]),('serie',[(a,poles[0]),*zip(poles,poles[1:]),(poles[-1],b)])]:
  danger=0
  for edge in edges:
   live=propagation([e for e in edges if e!=edge])
   risk=a in live and not live.intersection(poles)
   danger+=risk
   w.writerow([name,'-'.join(edge),int(a in live),len(live.intersection(poles)),int(risk)])
  assert danger==int(name=='branche')
