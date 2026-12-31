import sys,csv,math
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
a=lire('busH01',60)
for r in a:
 R=2200*float(r['k']);C=float(r['cap']);u=float(r['rail']);d=float(r['rd'])
 assert abs(r['rise']-math.log(7/3)*R*C)<.5e-9
 assert abs(r['lo']-u*d/(R+d))<1e-4
with open('busH01.csv','w') as f:
 w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
print('Temps de montée 30–70 % en ns',*[fn(x['rise'] for x in a)*1e9 for fn in (min,max)])
print('Au-dessus de 300 ns',sum(x['rise']>300e-9 for x in a),'sur',len(a))
print('Maximum bas V',max(x['lo'] for x in a),'courant maximal mA',1000*max(x['lowcurrent'] for x in a))
