"""Extraction des enveloppes non probabilistes. Températures en degrés Celsius."""
import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
def serie(nom,n):
 data=lire(nom,n)
 with open(nom+'.csv','w') as f:
  w=csv.DictWriter(f,data[0],delimiter=';');w.writeheader();w.writerows(data)
 return data
data=serie('sonde',81)
for code in ('0','1','2'):
 d=[x for x in data if x['panne']==code]
 print('sonde',code,sum(x['permis']>.5 for x in d),sum(x['horsplage']>.5 for x in d),min(x['froid'] for x in d),max(x['chaud'] for x in d))
data=serie('limites',72)
for i in ('0','1','2'):
 d=[x for x in data if x['choix']==i and x['mode']=='1' and x['etat']=='0']
 a,b=min(x['charge_a'] for x in d),max(x['charge_a'] for x in d)
 print(i,a,b,max(x['pertes_w'] for x in d),1.6/a)
