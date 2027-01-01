"""Contrôle du câblage logique de U301 et états attendus. Pas de modèle de délai."""
import csv
from itertools import product
def rows(s):
 with open(s+'.csv') as f:return list(csv.reader(f,delimiter=';'))[1:]
nets={(r,p):n for r,p,_,_,n in rows('connexions')}
values={r:v for _,r,v,*_ in rows('BOM')}
opens={n:int(c) for n,c,*_ in rows('Reseaux')}
assert values['U301']=='SN74HCS08BQAR'
assert nets['U301','14']=='V33' and nets['U301','7']=='GND'
data=[['Requête','GPIO','Rappel_GND','Broche_U301_A','Broche_U301_B','Broche_U301_Y','Commande','Récepteur','Ouverts_requête','Ouverts_ESP_EN','Ouverts_sortie','ESP_EN','REQ','Y_attendu']]
for i,(req,y,pins,load,pad) in enumerate([('REQ_IO','EN_IO',(1,2,3),'U151','3'),('REQ_A','EN_A',(4,5,6),'U152','3'),('REQ_D','EN_CORE',(9,10,8),'U153','3')]):
 r='R'+str(151+i)
 assert values[r]==('10k','10k','4k7')[i] and nets[r,'1']==nets['U4',str(32+i)]==req and nets[r,'2']=='GND'
 assert [nets['U301',str(p)] for p in pins]==[req,'ESP_EN',y]
 assert nets[load,pad]==y
 for enable,request in product((0,1),repeat=2):
  data.append([req,39+i,values[r],*pins,y,load+'.'+pad,opens[req],opens['ESP_EN'],opens[y],enable,request,enable&request])
assert {k for k,v in nets.items() if v=='EN_CORE'}=={('TP29','1'),('U301','8'),('U109','2'),('U601','1'),('U153','3')}
assert {k for k,v in nets.items() if v=='EN_A'}=={('U301','6'),('U152','3')}
assert {k for k,v in nets.items() if v=="EN_IO"}=={("U301","3"),("U151","3")}
assert opens["EN_IO"]==opens["REQ_IO"]==0
assert opens['EN_A']==opens['REQ_A']==0
assert all(opens[n]==0 for n in ('EN_CORE','ESP_EN','REQ_D'))
with open('Commandes.csv','w') as f:csv.writer(f,delimiter=';',lineterminator='\n').writerows(data)
assert {k for k,v in nets.items() if v=="RESETB"}=={("J2","19"),("Q1","3"),("R38","1"),("TP26","1"),("U95","12"),("U96","12"),("U97","12")}
assert opens["RESETB"]==0 and nets["R38","2"]=="DOVDD" and values["R38"]=="1k5"
assert nets["Q1","1"]=="KILL_LOCAL" and nets["Q1","2"]=="GND"
assert {k for k,v in nets.items() if v=="PWDN"}=={("J2","17"),("Q2","3"),("R39","1")}
assert opens["PWDN"]==0 and nets["R39","2"]=="DOVDD" and values["R39"]=="1k5"
assert nets["Q2","1"]=="GATE_PWDN" and nets["Q2","2"]=="GPIO13"
for net,pin,gpio,r in [('SIO_C','20','23','R24'),('SIO_D','22','22','R25')]:
 assert {k for k,v in nets.items() if v==net}=={('J2',pin),('U4',gpio),(r,'1')}
 assert opens[net]==0 and nets[r,'2']=='DOVDD' and values[r]=='1k5'
assert {k for k,v in nets.items() if v=="GPIO13"}=={("Q2","2"),("U4","21")} and opens["GPIO13"]==0
assert {k for k,v in nets.items() if v=="GPIO12"}=={("U4","20"),("R110","2"),("U110","3")}
assert opens["GPIO12"]==1 and nets["R110","1"]=="DOVDD"
assert values["R110"]=="4k7" and opens["DOVDD"]==0 and opens["ADC_A"]==0
