"""Borne résistive par addition pessimiste de toutes les branches du réseau."""
import csv,math,subprocess,tempfile,pathlib,pcbnew as k
def bilan(path):
 b=k.LoadBoard(str(path.resolve()))
 ts=list(b.GetTracks())
 d={}
 for n in ['/AON','/GND','total']:
  t=[x for x in ts if x.GetNetname()==n or n=='total']
  nv=sum(isinstance(x,k.PCB_VIA) for x in t)
  l=sum(k.ToMM(x.GetLength()) for x in t if not isinstance(x,k.PCB_VIA))
  d[n]=(round(l,3),nv,round(1.724e-5*(l/(.16*.035)+nv*1.6/(math.pi*.3*.020)),7))
 return d
with tempfile.TemporaryDirectory() as tmp:
 path=pathlib.Path(tmp,'v1.kicad_pcb')
 path.write_bytes(subprocess.check_output(['git','show','a165935:02-Embedded/02-Hardware/Amine/Cyclope-P1G/06-relachement/KiCad/Verrou.kicad_pcb']))
 a=bilan(path)
b=bilan(pathlib.Path('KiCad/Verrou.kicad_pcb'))
with open('bornes.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['version','reseau','mm','vias','somme_ohm'])
 for i,s in enumerate([a,b]):
  for n,m in s.items(): w.writerow([i,n,*m])
pathlib.Path('boucle.cir').write_text(f'''F7 alimentation de laboratoire - enveloppe continue haute
.step param version list 0 1
.step param courant list 1m 10m 30m
.step param tempcu list 20 60
.param facteur=1+.00393*(tempcu-20)
Vsource cc 0 2.8
Raller cc aon {{facteur*if(version==0,{a['/AON'][2]},{b['/AON'][2]})}}
Icharge aon masse {{courant}}
Rretour masse 0 {{facteur*if(version==0,{a['/GND'][2]},{b['/GND'][2]})}}
.tran 1m
.meas tran perte MAX (V(cc)-V(aon,masse))
.end
''')
