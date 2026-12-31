"""Entrée texte limitée aux en-têtes X-Banc-Prev d’une connexion HTTPS."""
import csv,math,sys
def lire(lines):
 prev=None
 for l in lines:
  if not l.startswith('X-Banc-Prev: '):raise ValueError('Conserver uniquement X-Banc-Prev')
  n,t,p,r,c,e,b=map(int,l.split(':',1)[1].split(','))
  if not (0<n<=4294967295 and 0<=p<=r<=c<=e and 0<=t<=r and 0<b<=819200):
   raise ValueError('Chronologie ou taille invalide')
  if prev:
   k,f,photo,fin=prev
   if n!=k+1 or t<fin or p<=photo:raise ValueError('Rupture, mélange de sessions ou image répétée')
   periode=t-f
  else:periode=None
  prev=n,t,p,e
  yield dict(numero=n,debut_us=t,photo_us=p,attente_us=r-t,traitement_us=c-r,envoi_us=e-c,age_fin_us=e-p,octets=b,periode_us=periode)
def analyser(lines):
 a=list(lire(lines))
 if len(a)<2:raise ValueError('Deux mesures successives au minimum')
 duree=a[-1]['debut_us']-a[0]['debut_us']
 if duree<=0:raise ValueError('Fenêtre vide')
 print('images/s entre débuts de cycle',round(1e6*(len(a)-1)/duree,4))
 for key in ('attente_us','traitement_us','envoi_us','age_fin_us','octets','periode_us'):
  vals=sorted(r[key] for r in a if r[key]!=None)
  print(key,'p50 p95 max',*[vals[math.ceil(q*len(vals))-1] for q in (.5,.95,1)])
 return a
if __name__=='__main__':
 with open(sys.argv[1]) as f:rows=analyser(f)
 with open(sys.argv[2],'x') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
