"""Solution à deux pôles de la décharge, convertisseur et PG à haute impédance."""
import csv,math,itertools
def circuit(r,c,leak,rce=10100,cce=1.2e-6):
    # C v' = I - v/R - (v-e)/Rce et Cce e' = (v-e)/Rce
    a=(1/r+1/rce)/c
    d=1/(rce*cce)
    delta=math.sqrt((a-d)**2+4*d/(c*rce))
    slow=2*d/(r*c*(a+d+delta))
    fast=(a+d+delta)/2
    end=r*leak
    u=(3.6-end)/(fast-slow)
    def values(t):
        s=math.exp(-slow*t)
        f=math.exp(-fast*t)
        e=end+u*(fast*s-slow*f)
        v=e-u*fast*slow*(s-f)/d
        return v,e
    tpeak=math.log(fast/slow)/(fast-slow)
    return values,values(tpeak)[1]-values(tpeak)[0]

def delay(fn,limit):
    lo,hi=0.,120.
    if fn(hi)[1]>=limit:return math.inf
    for _ in range(60):
        m=(lo+hi)/2
        if fn(m)[1]>limit:lo=m
        else:hi=m
    return hi
def ceiling(t):
    lo,hi=1.,1e5
    for _ in range(60):
        r=(lo+hi)/2
        if circuit(r,88e-6,10.6e-6)[0](t)[1]>.3:hi=r
        else:lo=r
    return lo
def equiv(r):return 1/(1/66570+1/(1.01*r))
res=[66570,66570,66570,equiv(10000),equiv(1000),6657]
if __name__=='__main__':
    with open('reprise.csv','w') as f:
        w=csv.writer(f,delimiter=';',lineterminator='\n')
        w.writerow('mode capacité_uF fuite_uA équivalent_ohms résidu_V t_CE_300mV_s t_CE_100mV_s pic_CE_moins_rail_V'.split())
        for m,c,i in itertools.product(range(6),[20,44,88],[.6,10.6,30,200]):
            r=res[m]
            fn,peak=circuit(r,c*1e-6,i*1e-6)
            w.writerow([m,c,i,round(r,3),round(r*i*1e-6,6),*[round(delay(fn,v),6) for v in (.3,.1)],round(peak,6)])
            if c==88 and i==10.6:print(m,*[round(delay(fn,v),5) for v in (.3,.1)],round(peak,4))
    for t in (.14,.25,.5,1,2):
        r=ceiling(t)
        print(t,'s : plafond Ω',round(r,2),'courant mA à 3,3 V',round(3300/r,3))
