import csv,math,pcbnew as k
from pathlib import Path
from collections import Counter
b=k.LoadBoard('KiCad/Quatre/Principal.kicad_pcb')
added=Counter()
for line in Path('ajouts.txt').read_text().splitlines():
 _,n,z,x,y,u,v,w=line.split()
 added[n]+=math.hypot(int(x)-int(u),int(y)-int(v))*.05
length=Counter()
for t in b.GetTracks():
 n=t.GetNetname().split('/')[-1]
 if n in added and not isinstance(t,k.PCB_VIA):length[n]+=k.ToMM(t.GetLength())
with open('longueurs.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['Indice','Réseau','Ajout_mm','Total_pistes_mm'])
 for i,n in enumerate(sorted(added)):w.writerow([i,n,round(added[n],6),round(length[n],6)])
assert len(added)==16
s=Path('../43-rappels/stop43.cir').read_text().replace('P1G F7','P1G111 F7').replace('673.2 990','673.2 686.8')
s=s.replace('17.296194',str(round(length['STOP'],6))).replace('19.249138','20').replace('Sio v gate','Sio v sortie').replace('R402 gate',f'Rpiste sortie gate {length["STOP"]*.01724*1.1965/(.1*15.2):.7f}\nR402 gate').replace('.save','.meas tran haut FIND V(gate) AT=90u\n.save')
Path('stop111.cir').write_text(s)
table=','.join(f'{i},{added[n]:.6f}' for i,n in enumerate(sorted(added)))
Path('pistes111.cir').write_text(f"""P1G111 added trace series resistance and stray capacitance
.step param numero 0 15 1
.step param ep list 15.2 35
.step param tempcu list 20 70
.step param cpf list .1 .3
.param mm=table(numero,{table})
Vessai src 0 3
Rserie src out {{.01724*(1+.00393*(tempcu-20))*mm/(.1*ep)}}
Cfil out 0 {{mm*cpf*1p}}
Icharge out 0 PWL(0 0 1u 0 1.01u 5m)
.meas tran chute FIND V(src,out) AT=2u
.meas tran capa PARAM mm*cpf
.tran 0 3u 0 10n
.end
""")
a,c=[r['carres'] for r in csv.DictReader(open('plans.csv'),delimiter=';') if r['net']=='V33']
s=Path('../110-distribution/v33110.cir').read_text().replace('P1G110','P1G111').replace('19.06679,19.39195',c+','+a)
assert c+','+a in s
Path('rail111.cir').write_text(s)
