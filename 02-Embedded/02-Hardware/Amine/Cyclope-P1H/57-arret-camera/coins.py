"""Enveloppes analytiques indépendantes. R en ohm, C en microfarads, t en microsecondes."""
import itertools,math,csv
def save(p,columns,rows):
 with open(p,'w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n')
  w.writerow(columns.split())
  w.writerows(rows)
def delay(c,core):
 # commande forcée à zéro derrière 1 kohm et impédance du pilote
 values=[]
 for v,rdrv,s,b,k,th in itertools.product([3.094,3.465],[10,70],[990,1010],[9900,10100],[.6,1.1],[.30 if core else .35,1]):
  rt=s+rdrv
  v0=v*b/(b+rt)
  rp=rt*b/(rt+b)
  values.append(c*k*rp*math.log(v0/th))
 return min(values),max(values)
def decay(core):
 return (240 if core else 300)*1.3*math.log((1.575 if core else 2.884)/.1)
dmin,dmax=delay(.01,True)
def candidate(ca,ci):
 amin,amax=delay(ca,False)
 imin,imax=delay(ci,False)
 return [ca,ci,dmin,dmax,amin,amax,imin,imax,amin-dmax,imin-amax,amin-dmax-decay(True),imin-amax-decay(False),imax+decay(False)]
rows=[candidate(a,i) for a,i in itertools.product([.1,.22,.33,.47,.68,1,1.5,2.2],[.47,1,1.5,2.2,3.3,4.7,6.8,10,15,22]) if i>a]
save('coins.csv','CA_uF CIO_uF Dmin Dmax Amin Amax IOmin IOmax marge_D_A marge_A_IO apres_100mV_D apres_100mV_A fin_IO_us',[[round(x,3) for x in r] for r in rows])
for r in rows:
 if r[0]==.22 and r[1]==1:print('essai',*[round(x,2) for x in r])
for idx in (8,10):
 good=[r for r in rows if r[idx]>0 and r[idx+1]>0]
 print('indice',idx,len(good),'sur',len(rows))
 if good:print('meilleur délai',*[round(x,2) for x in min(good,key=lambda r:r[-1])])
rows=[]
for v,ilim,dt in itertools.product([3.215,3.3,3.365],[10,60,150,300],[40,100,500,1000,2000,4000]):
 # Décharge I constante, arrêt du convertisseur. Seuil 3,094 V choisi pour le banc H48.
 rows.append([v,ilim,dt,round(ilim*.001*dt/(v-3.094),2),round(16*(v-3.094)/(.001*ilim),2)])
save('maintien.csv','V33_V courant_mA duree_us capacite_min_uF duree_16uF_us',rows)
