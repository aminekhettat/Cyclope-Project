from modele import *
print('Couplage source',len(cas))
export('plaques',[geom(n) for n in list(plates)[1:]])
# Ajouter les cellules cible sans pondérer les lignes historiques
rows=cas+[dict(x,capacite=str(c)) for c in (1.25,1.4,1.6) for x in cas if float(x['capacite'])==1.2]
def maximum(a):return round(float(np.max(a)),4)
def stats(T,amb):
 return dict(Tpcb=maximum(T[0]),Tblindage=maximum(T[1]),Tj_chargeur=maximum(T[2]),Tfacade=maximum(T[3]),Tlocal=maximum(T[4]),Tpeau=maximum(T[5]),Tcellule=maximum(T[6]),marge_peau=round(37.35-maximum(T[5]),4),marge_j=round(125-maximum(T[2]),4))
def run(dt):
 out=[];cha=[];raw=[];worst=0
 for a in arch:
  heat,t,q=elec(a,dt,rows)
  for n,h,amb in product(plates,[8,13],[25,35]):
   T=thermal(a,n,h,True,dt,heat,amb)
   for label,idx in [('180',np.arange(180)),('cible',np.arange(135,len(rows)))]:
    if label=='cible':idx=np.array([j for j,x in enumerate(rows) if float(x['capacite'])>=1.2])
    ok=t[idx]>=7200
    assert len(idx)==180
    out.append(dict(arch=a,plaque=n,h=h,amb=amb,lot=label,elec=sum(ok),nom=sum(ok&(T[5,idx]<37.35)),bas=sum(ok&(T[5,idx]<35.56)),**stats(T[:,idx],amb)))
   if dt==10:
    for j,x in enumerate(rows):
     raw.append(dict(arch=a,plaque=n,h=h,amb=amb,id=j+1,**{k:x[k] for k in ('capacite','resistance','profil','repos')},secondes=int(t[j]),soc=round(q[j],5),**{k:round(float(T[i,j]),4) for i,k in enumerate(['pcb','blindage','jonction','facade','local','peau','cellule','alu']) if n!='nu' or i!=7}))
   # charge hors port, palier deux heures à puissance imposée
   pars=list(product([.12,.4],[.32,.5],[3.3,3.7],[.8,.9] if a=='B' else [1]))
   P=np.array([charge(a,*arg) for arg in pars]).T
   U=thermal(a,n,h,False,dt,np.broadcast_to(P,(round(7200/dt),*P.shape)),amb)
   for j,(r,i,u,eta) in enumerate(pars):
    cha.append(dict(arch=a,plaque=n,h=h,amb=amb,r=r,i=i,u=u,eta=eta,Ppmic=round(P[2,j],5),**stats(U[:,j],amb)))
 if raw:
  raw[0]['alu']=''
  export('porte',raw)
 return out,cha
a,b=run(10);x,y=run(5)
export('bilan_porte',a);export('charge',b)
print('Écart 10 s et 5 s maxima de groupe, K',max(abs(l[k]-r[k]) for l,r in zip(a+b,x+y) for k in l if k.startswith('T')))
for tab in (a,b):
 for row in tab:
  if row['amb']!=35 or row['h']!=8:continue
  if tab is a and row['lot']!='cible':continue
  if tab is b and (row['i']!=.32 or row['r']!=.4 or row['u']!=3.3 or row['eta']==.9):continue
  if row['plaque'] in ('nu','plan','pont') and (tab is b or row['arch']!='A'):print(*[row.get(k,'-') for k in ('arch','plaque','elec','nom','Tj_chargeur','Tblindage','Tlocal','Tpeau','Tcellule')])
