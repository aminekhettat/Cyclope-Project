"""Rejeu RC sur les points de la trace TI, charge de R14 supposée négligeable."""
import sys,math,csv
from pathlib import Path
import numpy as np
h,b=Path(sys.argv[1]).read_bytes().split('Binary:\n'.encode('utf-16le'),1)
h=h.decode('utf-16le')
names=[i.split()[1] for i in h.split('Variables:\n')[1].splitlines() if i.startswith('\t')]
assert names[:8]==['time','V(en)','V(load)','V(out)','V(pg)','V(vin)','I(L1)','I(Vsys)'] and len(names)==9
arr=np.frombuffer(b,dtype=[('t','<f8'),('v','<f4',(8,))])
runs=np.split(arr,np.where(np.diff(np.abs(arr['t']))<0)[0]+1)
assert len(runs)==2
with open('puceH21.csv') as f:ref=list(csv.DictReader(f,delimiter=';'))
lines=[]
for j,q in enumerate(runs):
    t=np.abs(q['t'])*1e6
    v=q['v'][:,2].astype(float)
    pg=q['v'][:,3].astype(float)
    vin=q['v'][:,4].astype(float)
    assert abs(t[-1]-760)<.001 and abs(min(v[(t>=570)&(t<675)])-float(ref[j]['creux']))<.002
    # Critère interne de stabilisation, pas le seuil PG.
    settled=t[np.where(v<3.135)[0][-1]+1]
    pg2=t[np.where(pg>=2)[0][0]]
    assert abs(pg2-float(ref[j]['pgon'])*1e6)<1
    print('Pont',j,'dernier passage à 3,135 V et PG 2 V, µs',round(settled,3),round(pg2,3))
    for th in [3.,3.08,3.15]:
        below=(vin[:-1]<th)&(t[:-1]>=570)&(t[:-1]<675)
        dt=np.diff(t)
        duration=dt[below].sum()
        durations=[dt[i:k].sum() for i,k in zip(np.flatnonzero(np.diff(np.r_[False,below].astype(int))==1),np.flatnonzero(np.diff(np.r_[below,False].astype(int))==-1)+1)]
        print('SYS sous',th,'V, durée cumulée et séquence maximale µs',round(duration,4),round(max(durations,default=0),4))
    series=[]
    for cap in (100,220,1000):
        y=[0.]
        tau=9900*cap*.5*.001
        for a,b,dt in zip(v[:-1],v[1:],np.diff(t)):
            u=dt/tau
            k=-math.expm1(-u)
            y.append(y[-1]+(a-y[-1])*k+(b-a)*(1-k/u if u>1e-6 else u/2))
        e=np.array(y)
        pts=(t>=settled)&(t<=settled+50)
        margin=min(.25*v[pts]-e[pts])
        series.append(e)
        print(cap,'nF à 50 % marge basse minimale 50 µs en mV',round(margin*1000,3))
    for k in range(761):
        lines.append([j,k,*[round(float(np.interp(k,t,z)),6) for z in [vin,v,pg,*series]]])
with open('formes.csv','w') as f:
    w=csv.writer(f,delimiter=';',lineterminator='\n')
    w.writerow('pont us SYS V33 PG C100 C220 C1000'.split());w.writerows(lines)
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="950" height="460" viewBox="0 0 950 460"><rect width="100%" height="100%" fill="white"/><g font-family="sans-serif" fill="#19273d">']
def txt(x,y,text,n=14):
    svg.append(f'<text x="{x}" y="{y}" font-size="{n}">{text}</text>')
txt(32,32,'Démarrage du TPS63802 avec le pont 5,6 kΩ / 1 kΩ',21)
txt(32,55,'V33 et PG simulés par le modèle TI adapté. CHIP_PU calculé avec 50 % de capacité et R14 à 9,9 kΩ.')
for y in [0,.5,1,1.5,2,2.5,3,3.5]:
    txt(18,364-80*y,str(y))
    svg.append(f'<path d="M56 {360-80*y} h836" stroke="#d7dce5"/>')
for x in [0,100,200,300,400,500,600,700,760]:txt(50+1.1*x,385,str(x))
txt(900,385,'µs')
txt(19,80,'V')
for i,(c,key,label) in enumerate([('#133f73',3,'V33'),('#4188a2',4,'PG'),('#c5363e',5,'100 nF'),('#02836b',6,'220 nF'),('#82439c',7,'1 µF'),('#725c39',-1,'0,25 × V33')]):
    line=' '.join(f'{56+1.1*r[1]:.1f},{360-80*(r[key] if key>=0 else .25*r[3]):.2f}' for r in lines if r[0]==1)
    svg.append(f'<polyline points="{line}" fill="none" stroke="{c}" stroke-width="2"/><path d="M{50+145*i} 420 h24" stroke="{c}" stroke-width="4"/>')
    txt(82+145*i,425,label)
Path('demarrage.svg').write_text(''.join(svg+['</g></svg>\n']))
