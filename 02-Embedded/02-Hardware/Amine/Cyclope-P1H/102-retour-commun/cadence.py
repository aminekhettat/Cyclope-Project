"""Étude fréquentielle de la cadence et de la pente à résistance de sortie fixée."""
from spectral import modele,save,cases,np
rows=[]
for j,r,l in cases():
 for freq in (10,24):
  for edge in (.6,1,2,4):
   x,w=modele(r,l,freq,edge)
   clk=w['pclk']
   before=[];after=[];at=[];glitch=0
   for threshold in np.linspace(.25*3.094,.75*3.465,21):
    i=np.where((clk[1:]>=threshold)&(clk[:-1]<threshold))[0]
    glitch+=int(len(i)!=2)
   for bit,launch in [(1,2+500/freq),(0,2+1500/freq)]:
    bounds=(x>=launch)&(x<launch+12)
    start=x[bounds&(clk>=.25*3.094)][0]
    end=x[bounds&(clk<.75*3.465)][-1]+.002
    for n,y in w.items():
     if n in ('pclk','g'):continue
     one=n=='href' or (n.startswith('d') and bit)
     m=y-.75*3.465 if one else .25*3.094-y
     at.append(m[(x>=start-.03)&(x<=end+.03)].min())
   rows.append(dict(cas=j,R=r,L=l,MHz=freq,front_ns=edge,marge_mV=min(at)*1e3,
    seuils_atypiques=glitch,min_V=min(y.min() for n,y in w.items() if n!='g'),
    max_V=max(y.max() for n,y in w.items() if n!='g')))
save('cadence',rows)
for f in (10,24):
 for edge in (.6,1,2,4):
  a=[x for x in rows if x['MHz']==f and x['front_ns']==edge]
  print(f,edge,sum(x['marge_mV']>=0 and x['seuils_atypiques']==0 for x in a),round(min(x['marge_mV'] for x in a),3),max(x['seuils_atypiques'] for x in a))
