from pathlib import Path
import struct,sys,csv,math
def load(name,count,end):
 h,b=(Path(sys.argv[1])/(name+'H88.raw')).read_bytes().split('Binary:\n'.encode('utf-16le'),1)
 cols=[x.split()[1][2:-1].lower() for x in h.decode('utf-16le').splitlines() if x.startswith('\t')][1:]
 assert len(set(cols))==len(cols)==count
 t,*v=zip(*struct.iter_unpack('<d'+'f'*count,b))
 t=[abs(x)*1e9 for x in t]
 assert abs(t[-1]-end)<.01 and all(a<=b for a,b in zip(t,t[1:]))
 return t,dict(zip(cols,v))
def save(name,rows):
 with open(name+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
def cross(v,h,start,end):
 return [t[i]+(h-a)*(t[i+1]-t[i])/(b-a) for i,(a,b) in enumerate(zip(v,v[1:])) if start<=t[i]<end and (a<h<=b or a>h>=b)]
t,data=load('bus',99,26)
rows=[]
for n,v in data.items():
 if n.startswith('a'):continue
 k=int(n[1])
 for vdd in (3.3,3.465):
  hi=.75*vdd;lo=.25*vdd
  mid=min(b for a,b in zip(t,v) if 12<a<14)
  inp=data['a'+n] if n.startswith('s') else None
  for up,start,end in [(1,2,14.5),(0,14.5,26)]:
   pre=cross(v,lo if up else hi,start,end)
   post=cross(v,hi if up else lo,start,end)
   good=len(pre)==len(post)==1 and mid>=hi
   rows.append(dict(cas=k,voie=n[2:],type=n[0],VDD=vdd,front=up,Vmin=round(min(v),5),Vmax=round(max(v),5),MH_mV=round(1000*(mid-hi),3),
    entree_negative=int(inp is not None and min(inp)<0),sortie_negative=int(min(v)<0),hors_ESP=int(min(v)<-.3 or max(v)>vdd+.3),
    passages=len(pre)+len(post),stable=int(good),fin_ns=round(post[0]-start,5) if good else ''))
save('video',rows)
stats=[]
for k in range(3):
 for typ in 'ds':
  for vv in (3.3,3.465):
   g=[x for x in rows if (x['cas'],x['type'],x['VDD'])==(k,typ,vv)]
   assert len(g)==22
   ok=sum(x['stable'] for x in g)
   last=max(x['fin_ns'] for x in g) if ok==22 else None
   stats.append(dict(cas=k,type=typ,VDD=vv,valides=ok,minimum=min(x['Vmin'] for x in g),maximum=max(x['Vmax'] for x in g),marge_mV=min(x['MH_mV'] for x in g),entrees_neg=sum(x['entree_negative'] for x in g)//2,sorties_neg=sum(x['sortie_negative'] for x in g)//2,hors_ESP=sum(x['hors_ESP'] for x in g)//2,fin_ns=last,reste_40_ns=round(12.5-last,5) if last else ''))
save('bilan',stats)
t,data=load('od',10,4000)
rows=[]
for i,(a,b) in enumerate(zip('abcde','uvwxy')):
 v=data[b]
 x,y=[cross(v,2.716*f,1000,4000)[0] for f in (.3,.7)]
 h=cross(v,3.465*.75,1000,4000)
 rows.append(dict(pF=[35,75,120,75,75][i],rappel_k=(['aucun']*3+[45,10])[i],VOL=round(data[a][0],5),t30_70_ns=round(y-x,3),t10_90_ns=round(cross(v,2.716*.9,1000,4000)[0]-cross(v,2.716*.1,1000,4000)[0],3) if v[-1]>2.716*.9 else '',VIH_ns=round(h[0]-1001,3) if h else '',marge_mV=round((v[-1]-3.465*.75)*1e3,3)))
save('commandes',rows)
t,data=load('iso',10,16000)
rows=[]
for n,r,lat in zip('abcde',[1,1,1,.1,6],[.5,2,5,.5,5]):
 v=data[n]
 off=cross(data['e'+n],2,0,16000)[0]+8
 lim=16000*r*math.log(3.3/2.584)
 peak=max(max(0,2.584-b)*(11/105+4/1555) for a,b in zip(t,v) if .01<a<off)
 rows.append(dict(ohm=r,latence_us=lat,iso_ns=round(off,2),seuil_ns=round(lim,2),reserve_ns=round(lim-off,2),pic_avant_mA=round(peak*1000,3)))
save('retours',rows)
