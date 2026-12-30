import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
def serie(nom,n):
 data=lire(nom,n)
 with open(nom+'.csv','w') as f:
  w=csv.DictWriter(f,data[0],delimiter=';');w.writeheader();w.writerows(data)
 return data
t=serie('fenetre',384)
for v in sorted(set(x['alim'] for x in t)):
 a=[x for x in t if x['alim']==v]
 print(v,len(a),sum(x['horsplage']>.5 for x in a),min(x['froid'] for x in a),max(x['froid'] for x in a),min(x['chaud'] for x in a),max(x['chaud'] for x in a))
d=serie('autorisation',48)
for i in range(8):
 a=[x for x in d if int(x['cas'])==i]
 print(i,*[sum(x[k]<.4 for x in a) for k in ('depart','stable','incident','residuel')],min(x['actif'] for x in a),max(x['actif'] for x in a))
t=serie('reference',576)
for v in sorted(set(x['alim'] for x in t)):
 a=[x for x in t if x['alim']==v]
 print(v,len(a),sum(x['horsplage']>.5 for x in a),min(x['froid'] for x in a),max(x['froid'] for x in a),min(x['chaud'] for x in a),max(x['chaud'] for x in a),min(x['shunt_min'] for x in a))
d=serie('dynamique',48)
for i in range(8):
 a=[x for x in d if int(x['cas'])==i]
 print(i,*[sum(x[k]<.4 for x in a) for k in ('depart','stable','incident','residuel')],min(x['actif'] for x in a),max(x['actif'] for x in a))
