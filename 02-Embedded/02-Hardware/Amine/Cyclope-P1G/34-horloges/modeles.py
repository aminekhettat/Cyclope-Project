"""Extraire trois branches disjointes à partir des distances entre les trois ports."""
import csv
from pathlib import Path
rows=list(csv.DictReader(open('chemins.csv',encoding='utf-8-sig'),delimiter=';'))
def table(a):return 'table(rev,'+','.join(f'{i},{v:.6f}' for i,v in enumerate(a))+')'
projets=list(dict.fromkeys(r['profil'] for r in rows))
params=[];raa=[]
with open('branches.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['projet','reseau','source_mm','charge_mm','rappel_mm','vias_source','vias_charge','vias_rappel'])
 for p in projets:
  a=[r for r in rows if r['profil']==p]
  raa.append(float(a[0]['mOhm_35um']))
  for n in ('CMCLK','MCLK_ESP','CPCLK','PCLK'):
   def longueurs(c):
    values=[float(r[c]) for r in a if r['signal']==n]
    if len(values)==1:return values[0]/2,values[0]/2,0
    d,s,t=values
    return (d+s-t)/2,(d+t-s)/2,(s+t-d)/2
   l=longueurs('longueur_mm');v=longueurs('vias')
   assert min(l+v)>-.00001
   w.writerow([p,n,*[round(x,6) for x in l],*v])
   params.append([max(.02,x+y) for x,y in zip(l,v)])
def spec(i):return table([a[i] for a in params])
Path('fronts34.cir').write_text('''P1G F3 clocks, open-loop lines and branch loading
.step param rev 0 '''+str(len(params)-1)+''' 1
.step param edge list .5n 2n
.step param charge list 4p 12p
.step param impedance list 40 60
.step param drive list 18 42
.param rail={if(mod(rev,2),3.3,1.8)} pull={if(mod(rev,4)<2,1,0)}
.param src={'''+spec(0)+'''}
.param dst={'''+spec(1)+'''}
.param stub={'''+spec(2)+'''}
V1 a 0 PULSE(0 {rail} 1n {edge} {edge} 10n 30n)
R1 a b {drive}
T1 b 0 m 0 Z0={impedance} Td={src*6p}
T2 m 0 c 0 Z0={impedance} Td={dst*6p}
Riso m x {if(stub>.03,.001,1G)}
T3 x 0 y 0 Z0={impedance} Td={max(1,stub)*6p}
Riso2 y d {if(stub>.03,.001,1G)}
Rshort m d {if(stub>.03,1G,.001)}
C1 c 0 {charge}
R2 d 0 {if(pull,10k,1G)}
C2 d 0 {if(pull,.4p,1f)}
.save V(a) V(c)
.tran 0 18n 0 5p
.meas tran high MAX V(c)
.meas tran low MIN V(c) FROM 11n TO 18n
.meas tran delay TRIG V(a) VAL={rail/2} RISE=1 TARG V(c) VAL={rail/2} RISE=1
.end
''')
Path('analogique34.cir').write_text('''P1G F3 AVDD path
.step param rev 0 '''+str(len(projets)-1)+''' 1
.step param ipeak list .028 .056
.step param tc list 20 70
.step param ep list 25 35
.step param section list .8 1
.param rpath={('''+table(raa)+'''*.001*35/ep/section+2*.01724/(pi*.20*18))*(1+.00393*(tc-20))}
Vldo reg 0 2.772
Rout reg src .15
C206 src 0 1.1u
Rcu src j {rpath}
Icam j 0 PWL(0 .001 1u .001 2u {ipeak} 6u {ipeak} 7u .001)
.meas tran drop FIND V(src,j) AT=5u
.meas tran creux MIN V(j) FROM 1u TO 6u
.tran 0 9u 0 5n
.end
''')
