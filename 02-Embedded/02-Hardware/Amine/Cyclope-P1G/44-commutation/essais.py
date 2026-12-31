import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
a=lire('retour44',96)
for r in a:
 v=float(r['vdd'])
 r.update(bouton=int(min(r['idle'],r['restored'])>=.75*v and r['pressed']<=.25*v),rebond_haut=int(r['bounce']>=.75*v),sonde=int(r['pglo']<=.25*v and r['pghi']>=.75*v))
for key,vals in [('wet',[1e12,1e5,1e4,1e3]),('probe',[1e7,1e6,1e5])]:
 for n in vals:
  s=[r for r in a if float(r[key])==n]
  print(key,n,len(s),sum(r['bouton'] for r in s),sum(r['rebond_haut'] for r in s),sum(r['sonde'] for r in s),min(r['pghi']/float(r['vdd']) for r in s),max(r['sink'] for r in s))
with open('retour44.csv','w',newline='') as f:
 w=csv.DictWriter(f,a[0],delimiter=';');w.writeheader();w.writerows(a)
