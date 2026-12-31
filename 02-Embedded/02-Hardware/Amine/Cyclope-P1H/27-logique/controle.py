import sys,csv
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def read(n,c):
 a=lire(n+'H27',c)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
 return a
a=read('rampe',128)
for p in range(4):
 g=[x for x in a if int(x['ratio'])==p]
 print(p, 'montée descente haut bas',*[round(fn(x[k] for x in g),5) for fn,k in [(max,'up'),(max,'down'),(min,'high'),(max,'off')]],'échecs rampe, haut',sum(max(x['up'],x['down'])>=1.07 for x in g),sum(x['high']<1.2 for x in g))
a=read('nand',72)
for i in range(12):
 g=[x for x in a if int(x['scene'])==i]
 print(i,*[sum(x[k]>.5 for x in g) for k in ('pre','user','middle','post','closed','new')])
print('maxima minimum EN et KILL après nouvel appui',*[min(x[k] for x in a) for k in ('von','vk')])
a=read('touche',40)
for v in sorted(set(x['vccx'] for x in a)):
 g=[x for x in a if x['vccx']==v]
 print(v,'V ms/V min max, armement max ms',*[round(1e3*fn(x[k] for x in g),4) for fn,k in [(min,'dtpervolt'),(max,'dtpervolt'),(max,'arm')]])
a=read('choix',128)
for p in range(4):
 g=[x for x in a if int(x['ratio'])==p]
 print(p, 'montée descente haut bas',*[round(fn(x[k] for x in g),5) for fn,k in [(max,'up'),(max,'down'),(min,'high'),(max,'off')]],'échecs choix, haut',sum(max(x['up'],x['down'])>=1.07 for x in g),sum(x['high']<1.2 for x in g))
a=read('fuite',36)
for c in range(3):
 print('R11',c,'marges hautes V',*[round(float(x['mh']),4) for x in a if int(x['code'])==c and float(x['supply'])==3.16])
a=read('retenu',72)
for i in range(12):
 g=[x for x in a if int(x['scene'])==i]
 print(i,*[sum(x[k]>.5 for x in g) for k in ('pre','user','middle','post','closed','new')])
print('maxima minimum EN et KILL après nouvel appui',*[min(x[k] for x in a) for k in ('von','vk')])
for arch in ['Ac','B']:
 with open('../19-monocarte/nomenclature.csv') as f: ref=[x for x in csv.DictReader(f,delimiter=';') if x['variante']==arch]
 with open('nomenclature.csv') as f: new={x['Repère']:x['LCSC'] for x in csv.DictReader(f,delimiter=';')}
 vals=[new.get(t['repère'],t['code']) for t in ref if t['repère']!='R86']
 print(arch,len(set(vals)),len(vals))
a=read('humidite',36)
for c in range(3):
 print('R11',c,'marges hautes V',*[round(float(x['mh']),4) for x in a if int(x['code'])==c and float(x['supply'])==3.16])
a=read('marge',72)
for i in range(12):
 g=[x for x in a if int(x['scene'])==i]
 print(i,*[sum(x[k]>.5 for x in g) for k in ('pre','user','middle','post','closed','new')])
print('maxima minimum EN et KILL après nouvel appui',*[min(x[k] for x in a) for k in ('von','vk')])
for rm in (1e6,1.6e6,2.2e6):
 current=4.8/(297e3*.99)+4.8/(rm*.99)+1e-6*138370/(158400+138370)
 print('Charge DC sortie PILOTE µA à 4,8 V',rm,round(current*1e6,3))
