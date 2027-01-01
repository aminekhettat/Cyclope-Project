from modele174 import *
from itertools import product
pins={(r['Ref'],r['Pad']):r['Net'] for r in read('../154-chgled/connexions.csv')}
bom={r['Repere']:r for r in read('../154-chgled/BOM.csv')}
assert pins['R95','1']==pins['U161','4']=='DRV' and pins['R95','2']=='GND'
assert bom['R95']['Valeur']=='1k'
assert all(bom[r]['Valeur']=='1k5' for r in ('R24','R25','R39'))
assert [bom[u]['Fabricant_MPN'] for u in logic[:3]]==['TXU0104RUTR']*3
assert bom['U161']['Fabricant_MPN']=='74LVC1G08GW,125'
for tx,ack in product((0,1),(False,True)):
 pull=courants(20,10,.25,15,'ACK' if ack else 'Repos')[2]
 a={u:(.010-sum(pull.values()))*(.3 if u in logic[:3] else .05) for u in logic}
 b={u:.020/3 for u in logic[:3]}
 x=point(a,b,pull,0,ack,tx)
 y=c.sim(157,'Capture',tx,3.7,.14,70,0,0,rappels=pull,ack=ack,total=.010,reseau=matrix('DOVDD',157,True))
 assert max(abs(x[i]-y[i]) for i in [0,*range(2,12)])<1e-8
rows=[]
for (x,p),act,cl,tx,bus in product([(20,10),(24,10),(24,12),(24,24)],(.25,.5),(8,15,30),(0,1),('Repos','Ecriture','ACK')):
 a,b,pull,r95=courants(x,p,act,cl,bus)
 args=a,b,pull,r95,bus=='ACK',tx
 v=point(*args)
 u=point(*args,fine=False)
 mim=1000*(v[6]-2.705)
 rows.append([x,p,act,cl,tx,bus,*[1000*t for t in (r95,a['U161']-r95,sum(a.values())-a['U161'],sum(pull.values()),sum(a.values())+sum(pull.values()),sum(b.values()))],
              *v[:12],v[12],mim-40*v[13],mim-80*v[13],1000*(u[6]-v[6])])
emit('Grille','XCLK PCLK Activite Charge_pF TX Bus R95_mA Porte_mA TXUA_mA Rappels_mA Aux_mA TXUB_mA Ib_A Buck_A Bat_V SYS_V Vin_V Entree_V IO0_V Logique_V AV0_V VinLDO_V DV0_V ESP_V MaxFPC_mOhm Marge40_mV Marge80_mV Delta_GND_mV',rows)
for bus in ('Repos','Ecriture','ACK'):
 z=[r for r in rows if r[5]==bus]
 print(bus,len(z),[(round(min(r[i] for r in z),5),round(max(r[i] for r in z),5)) for i in (10,11,-4,-3,-2,-1)],sum(r[-3]>=0 for r in z),sum(r[-2]>=0 for r in z))
