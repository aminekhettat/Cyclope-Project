import csv
from pathlib import Path
src=Path('../73-veille/veille73.cir').read_text()
a=list(csv.DictReader(open('traces.csv'),delimiter=';'))
s=src[:src.index('* 0 USB only')].replace('cas=if(scenario==0,0,2)','cas=2')
for i in range(10):
 p=[int(r['temps_ms']) for r in a if int(r['cas'])==i and r['front']=='1']
 if i==7:p+=list(range(4700,8000,200))
 assert len(set(p))==len(p) and p==sorted(p)
 s+=f'V{i} b{i} 0 PWL(0 0 '+' '.join(f'{t}m 0 {t*1000+1}u 1 {t+1}m 1 {t*1000+1001}u 0' for t in p)+')\n'
s+='Bkick kick 0 V=if(V(en)<1,1,'+'+'.join(f'if(scenario=={i},V(b{i}),0)' for i in range(10))+')\n'
s+=src[src.index('Ctime chrono'):].replace(' & !(scenario==7)','').replace('{if(scenario==6,1T,.3)}','.3').replace('{if(scenario==8,10000,if(scenario==9,100,1T))}','1T').replace('FROM 6.8','FROM 6.95')
Path('traces74.cir').write_text(s)
