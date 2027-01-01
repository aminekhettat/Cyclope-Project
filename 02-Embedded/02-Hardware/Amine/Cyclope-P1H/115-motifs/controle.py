from generer import *
assert len(rows)==160 and len({(par(q),q['borne']) for q in rows})==160
with open('ecarts.csv') as f:raw=list(csv.DictReader(f,delimiter=';'))
assert len(raw)==120 and max(float(q['ecart_mV']) for q in raw)<4.18
result=[]
for q,u in zip(rows[::2],rows[1::2],strict=True):
 assert q['borne']=='min' and u['borne']=='max' and par(q)==par(u)
 r,l,c,edge=par(q)
 # DOVDD = 2,8 V, excursion symétrique. Réserve de tri de 50 mV aux seuils.
 k=max(0,-float(q['ratio']))
 floor=(.05+2.8*k)/(1+2*k)
 ceiling=min(.56-.05,2.8-1.92-.05)
 assert float(u['V280'])<=5.45
 result.append(dict(R=r,L=l,pF=c,rampe_ns=edge,Vmin=float(q['V280']),Vmax=float(u['V280']),
    VOL_min=floor,VOL_max=ceiling,compatible=int(floor<=.14<=ceiling)))
save('tri',result)
for r in (35,65):
 for edge in (1,2,4,6):
  pairs=[[q for q in result if q['R']==r and q['rampe_ns']==edge and q['L']==l] for l in (0,.2,1,2,5)]
  assert all(len(p)==2 for p in pairs)
  print(r,edge,*[round(1000*max(q['VOL_min'] for q in p),2) for p in pairs])
for profile in ('V270','V280','V300'):
 low=[float(q[profile]) for q in rows[::2]]
 high=[float(q[profile]) for q in rows[1::2]]
 print(profile,min(low),max(high),sum(v<0 for v in low),sum(v<-.5 for v in low))
