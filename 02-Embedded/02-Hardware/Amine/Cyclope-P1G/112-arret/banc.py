import csv,math,pcbnew as k
from pathlib import Path
from collections import Counter
b=k.LoadBoard('KiCad/Quatre/Principal.kicad_pcb')
added=Counter()
for line in Path('ajouts.txt').read_text().splitlines():
 if line.startswith("V"):continue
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
assert len(added)==14
s=Path('../111-commandes/stop111.cir').read_text().replace('P1G111','P1G112').replace('50p+20*.2p',f'50p+{length["MR_N"]:.6f}*.2p')
Path('stop112.cir').write_text(s)
s=Path('../90-fronts/compact90.cir').read_text().replace('P1G90','P1G112')
for net,part,node in [('RUN_EN','Rligne','en'),('INH','Rwire','inh')]:
 s=s.replace('1G,2)}\n'+('Lligne' if node=='en' else 'Cwire'),f'1G,2+{length[net]:.6f}*.01724*1.1965/(.1*15.2))}}\nC{net} {node} 0 {length[net]*.25:.6f}p\n'+('Lligne' if node=='en' else 'Cwire'))
assert 'CRUN_EN' in s and 'CINH' in s
Path('commande112.cir').write_text(s)
table=','.join(f'{i},{added[n]:.6f}' for i,n in enumerate(sorted(added)))
Path('pistes112.cir').write_text(f"""P1G112 added trace series resistance and stray capacitance
.step param numero 0 13 1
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
for net,orig in [('BAT','25.73929,26.09277'),('V33','19.06679,19.39195')]:
 a,c=[r['carres'] for r in csv.DictReader(open('plans.csv'),delimiter=';') if r['net']==net]
 s=Path('../110-distribution/'+net.lower()+'110.cir').read_text().replace('P1G110','P1G112').replace(orig,c+','+a)
 assert c+','+a in s
 Path(net.lower()+'112.cir').write_text(s)
s=Path('../41-arret/bus41.cir').read_text().replace('P1G F8','P1G112 F8').replace('59.569195 46.334524',str(round(length['BAT_SCL'],6))).replace('.step param mm list ','.param mm=')
Path('bus112.cir').write_text(s)
s=Path('commande112.cir').read_text().replace('.step param mode 0 9 1','.param mode=3').replace('.step param fuite list 100Meg 100k 10k 1k 100','.step param fuite list 100Meg 100k 10k 1k 100\n.step param rampe list 10n 1u 10u 100u').replace('520u 4.4','{510u+rampe} 4.4').replace('.meas tran pic ','.meas tran viable MAX if(V(sys)>=1.6,V(en),0) FROM 500u TO 1.999m\n.meas tran duree INTEG if(V(sys)>=1.6,if(V(en)>=1.07,1,0),0) FROM 500u TO 1.999m\n.meas tran pic ')
Path('froid112.cir').write_text(s)
s=s.split('.meas tran pic ')[0].replace('PWL(0 0 10u 0 10.02u 5.25)','5.25').replace('510u','100n').replace('500u TO 1.999m','90n TO 300n').replace('100Meg 100k 10k 1k 100','10k 1k 100').replace('.step param rampe list 10n 1u 10u 100u','.param rampe=10n\n.step param pas list 100p 25p').replace('.tran 0 18m 0 2u','.tran 0 300n 0 {pas}\n.options plotwinsize=0')
Path('front112.cir').write_text(s+'.end\n')
