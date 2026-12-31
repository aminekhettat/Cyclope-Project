import sys,csv
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def bilan(name,n):
 rows=lire(name,n)
 with open(name+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
 for v in sorted(set(x.get('direct','P') for x in rows)):
  print(name,v,'scène | EN avant, à 860 ms, 1550 ms, 1900 ms ou max USB, avant et après nouvel appui | courant R11 max avant nouvel appui µA')
  for i in range(5 if name.startswith('usb') else 12):
   g=[x for x in rows if x.get('direct','P')==v and int(x['scene'])==i]
   assert len(g)==6
   print(i,*[sum(x[k]>.5 for x in g) for k in ('pre','user','middle','post','closed','new')],round(1e6*max(x['quiescent'] for x in g),2))
bilan('killH23',144)
bilan('piloteH23',72)
bilan('usbH23',30)
bilan('pilote100H23',72)
bilan('usb100H23',30)
