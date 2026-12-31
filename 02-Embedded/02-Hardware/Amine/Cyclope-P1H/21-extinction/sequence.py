"""Croisement des deux phases sur la même carte. PG peut être absent au repos."""
from reprise import circuit,delay,res
import math,csv,itertools
def clock(v,e,tr,rc):
    # Sous rampe linéaire du niveau v à 3,3 V et condition initiale e
    er=3.3+(e-v)*math.exp(-tr/rc)-(3.3-v)*rc/tr*(-math.expm1(-tr/rc))
    return 3.3-(3.3-er)*math.exp(-50e-6/rc)
def test(m,cap,cf,capout,feed,wait,tr):
    r=res[m]
    fn,peak=circuit(r,capout*1e-6,feed*1e-6,10100,cap*1e-9*cf)
    v,e=fn(wait)
    e50=clock(v,e,tr*1e-6,9900*cap*1e-9*cf) if v<3.3 else 3.6
    return (v,e,e50,peak,int(e50<=.825),int(v<.3 and e<.3 and e50<=.825 and peak<=.30))
def rows():
    for m,cap,wait,tr in itertools.product((0,3,4,5),(100,220,1000),(.106,.246,.5,1,1.7,2,3,5),(100,300,500,1000)):
        values=[test(m,cap,cf,c,feed,wait,tr) for cf,c,feed in itertools.product((.5,1.,1.2),(20,44,88),(.6,10.6))]
        yield [m,cap,wait,tr,*[round(max(i[k] for i in values),6) for k in range(4)],sum(i[4] for i in values),sum(i[5] for i in values),len(values)]
with open('sequence.csv','w') as f:
    w=csv.writer(f,delimiter=';',lineterminator='\n')
    w.writerow('mode C12_nF arrêt_s montée_us V33_max CE_max CE50_max excès_max bas_50us tri cas'.split())
    data=list(rows())
    w.writerows(data)
print('Cas analytiques',sum(r[-1] for r in data))
for m,cap in itertools.product((0,3,4,5),(100,220,1000)):
    print('mode',m,'C12',cap,'plus court arrêt passant tous les coins pour rampes 100/300/500/1000 µs',*[min([r[2] for r in data if r[:2]==[m,cap] and r[3]==tr and r[-2]==r[-1]],default='—') for tr in (100,300,500,1000)])
def segment(r,c,i,v0,e0):
    d=1/(10100*1.2e-6)
    a=(1/r+1/10100)/c
    gap=math.hypot(a-d,2*math.sqrt(d/(10100*c)))
    p=2*d/(r*c*(a+d+gap))
    q=(a+d+gap)/2
    steady=i*r
    fast=((e0-v0)*d-p*(e0-steady))/gap
    slow=e0-steady-fast
    def rail(t):
        return steady+slow*(1-p/d)*math.exp(-p*t)+fast*(1-q/d)*math.exp(-q*t)
    return rail,lambda t:steady+slow*math.exp(-p*t)+fast*math.exp(-q*t)
def saturated(r,c,i):
    v,e=segment(1/(1/r+i/.1),c,3.6*i/.1,3.6,3.6)
    left,right=0.,10.
    for _ in range(60):
        t=(left+right)/2
        if v(t)>3.5:left=t
        else:right=t
    post,_=segment(r,c,i,v(right),e(right))
    return lambda t:v(t) if t<=right else post(t-right)
# Vérifier le modèle de deux condensateurs face à LTspice sous PG ouvert.
with open('perteH21.csv') as f:
    errors=[]; capped=[]
    for r in csv.DictReader(f,delimiter=';'):
        if r['pg']!='ouvert' or float(r['injection_uA'])>10.6:continue
        model,peak=circuit(res[int(r['topology'])],float(r['cap_uF'])*1e-6,float(r['injection_uA'])*1e-6)
        limited=saturated(res[int(r["topology"])],float(r["cap_uF"])*1e-6,float(r["injection_uA"])*1e-6)
        for t,k in ((.14,'v140'),(.5,'v500'),(1,'v1'),(2,'v2'),(9.999,'v10')):
            capped.append(abs(limited(t)-float(r[k])))
            errors.append(abs(model(t)[0]-float(r[k])))
print('Validation à source constante contre source plafonnée',len(errors),'écart max mV',max(errors)*1000)
print("Même loi plafonnée, écart max mV",max(capped)*1000)
assert len(capped)==180 and max(capped)<.005
