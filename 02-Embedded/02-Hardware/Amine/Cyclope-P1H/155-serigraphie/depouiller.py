from pathlib import Path
import csv,re,itertools
log=Path('ledH154.log').read_text()
cases=[tuple(map(float,row)) for row in re.findall(r'\.step supply=(\S+) vf=(\S+) cas=(\S+)',log)]
assert len(cases)==36 and set(cases)==set(itertools.product([1.8,2.5,3,3.3],[1.8,2,2.4],[0,1,2]))
def measure(name):
 block=log.split('Measurement: '+name+'\n')[1].splitlines()[1:37]
 assert [int(r.split()[0]) for r in block]==list(range(1,37))
 return [float(r.split()[1]) for r in block]
series=dict(zip(cases,zip(measure('led_a'),measure('eteinte_a'),measure('cuivre'))))
with open('Led.csv','w') as f:
 out=csv.writer(f,delimiter=';',lineterminator='\n')
 out.writerow(['VRTC_V','Vf20mA_V','Cas','Allumee_uA','Bloquee_nA','Chute_mV','Ecart_ideal_uA'])
 for (v,d,k),(a,b,c) in sorted(series.items()):
  out.writerow([v,d,int(k),round(a*1e6,5),round(b*1e9,5),round(c*1000,7),round((series[v,d,0][0]-a)*1e6,5)])
  assert 0<=c<.001 and abs(b)<1e-9 and 0<a<.0013
