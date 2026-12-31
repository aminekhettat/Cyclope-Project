import sys,csv,math
sys.path.insert(0,'../05-verrou')
from resultats import lire
def save(n,a):
 with open(n+'.csv','w',newline='') as f:
  w=csv.DictWriter(f,a[0],delimiter=';');w.writeheader();w.writerows(a)
a=lire('courant56',216)
for x in a:
 exp=float(x['source'])-10*float(x['pointe'])*float(x['tx'])
 x['exact_A']=round(exp,6)
 x['erreur_mA']=round(1000*(x['moyenne']-exp),5)
 x['ambigu']=int(x['echantillon']>.02 and x['moyenne']<-.02)
 assert abs(x['erreur_mA'])<2,x
 assert abs(x['pertes']-float(x['rs'])*x['efficace']**2)<1e-5
save('courant56',a)
print("Désaccord de signe au-delà de 20 mA",sum(x['ambigu'] for x in a),"/216")
for k in ('moyenne','efficace','maxmv','minbat','minentree','pertes','erreur_mA'):
 print(k,round(min(x[k] for x in a),6),round(max(x[k] for x in a),6))
z=lire('bus56',180)
for x in z:
 x['valide']=int(x["tr"]<=300e-9 and x['bas']<=.6 and x['haut']>=.75*float(x['rail']) and x['imax']<=.003)
save('bus56',z)
print("C_pF | cas conformes /36 | temps de montée max en ns | bas max V | courant max mA")
for cp in [30,100,200,400,600]:
 m=[x for x in z if round(1e12*float(x['charge']))==cp]
 assert len(m)==36
 print(cp,sum(x['valide'] for x in m),round(max(x['tr'] for x in m)*1e9,1),round(max(x['bas'] for x in m),3),round(max(x['imax'] for x in m)*1000,3))
g=lire('gear56',216)
h=lire('front56',24)
for x,y in zip(a,g):
 assert all(x[n]==y[n] for n in ('source','pointe','tx','rs','pack','rb'))
 assert abs(x['exact_A']-y['moyenne'])<.002
 assert x['ambigu']==int(y['echantillon']>.02 and y['moyenne']<-.02)
for z in h:
 assert abs(z['maxmv']-1e3*float(z['rs'])*float(z['pointe']))<.03
for rows,nom in [(g,'gear56'),(h,'front56')]:
 save(nom,rows)
 print(nom,'pic mV',max(x['maxmv'] for x in rows),'minimum chargeur V',min(x['minentree'] for x in rows))
print('RMS et pertes max',max(x['efficace'] for x in g),max(x['pertes'] for x in g))
for n in ('initial56','cuivre56'):
 a=lire(n,16)
 save(n,a)
 print(n,'chute max mV',max(x['chute'] for x in a)*1000,'minimum chargeur V',min(x['minentree'] for x in a))
