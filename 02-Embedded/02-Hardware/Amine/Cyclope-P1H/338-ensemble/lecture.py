"""Simultanéité des pertes et des retours, sources du trajet et registre des incertitudes."""
from charges import *
fab=sys.argv[1]
ledger=[];couples=[];local=[];detail=[]
for key,seq in scenarios(fab):
 k=1+.00393*(key[2]-20)
 for n in steps:
  if n.startswith('LX'):continue
  total=sum(d*sum(i*v[n,p] for p,i in c[n].items()) for d,c,v,m,f in seq)/200
  selfsum=sum(d*k*1000*sum(i*i*matrix(fab,n)[p][p] for p,i in c[n].items()) for d,c,v,m,f in seq)/200
  assert total>=-1e-8
  ledger.append([*key,n,total,selfsum,total-selfsum,10000/total if total>1e-6 else None])
 for j,(d,c,v,m,f) in enumerate(seq):
  loops={'Pack':[('BAT','pack'),('GND','pack')],
   'USB':[('USB5','prise'),('VBUS','entree'),('GND','prise')],
   'Convertisseur':[('VSYS','buck'),('GND','buck')],
   'WROOM':[('V33','radio'),('GND','radio')],
   'IO':[('AL1','io'),('DOVDD','io'),('GND','io')],
   'AV':[('AL2','analogique'),('AVDD','analogique'),('GND','analogique')],
   'DV_amont':[('V33','coeur'),('VIN_D','coeur'),('GND','ldo')],
   'Voyant':[('VRTC','led'),('LED_A','led'),('CHGLED','led')]}
  for label,pairs in loops.items():
   pos=sum(v[pair] for pair in pairs if pair[0]!='GND')
   ground=sum(v[pair] for pair in pairs if pair[0]=='GND')
   if not any(abs(c[n][p])>1e-8 for n,p in pairs):continue
   couples.append([*key,j,d,label,pos,ground,pos+ground,f or 'OK'])
  if c['DVDD']['coeur']:
   ground=v['GND','coeur']-v['GND','ldo']
   couples.append([*key,j,d,'DV_aval',v['DVDD','coeur'],ground,v['DVDD','coeur']+ground,f or 'OK'])
  if c['V33']['video'] or c['DOVDD']['video']:
   for chip in ('U95','U96','U97','U109','U161'):
    for n in (['DOVDD','V33'] if chip in ('U95','U96','U97') else ['DOVDD']):
     pos=1000*k*sum(i*matrix(fab,n)[chip][p] for p,i in c[n].items())
     ground=v['GND',chip]-(v['GND','buck'] if n=='V33' else 0)
     if n=='DOVDD':pos+=v['AL1','io']
     couples.append([*key,j,d,n+'_'+chip,pos,ground,pos+ground,f or 'OK'])
  for n in c:
   for p,i in c[n].items():
    detail.append([*key,j,d,n,p,i,v[n,p],f or 'OK'])
header='Fab Coin Cu_C Voc_V Cellule_ohm Profil USB_A '
write('Bilans-'+fab,header+'Net Total_mW Diagonale_mW Croises_mW Rth10_K_W',ledger)
write('Retour-'+fab,header+'Phase ms Trajet Aller_mV Retour_mV Total_mV Echec_phase',couples)
write('Detail-'+fab,header+'Phase ms Net Port A mV Echec_phase',detail)
for r in couples:
 if r[1]=='Chaud' and r[5]=='Charge_active' and r[6]==1 and r[7]==3 and r[9] in ('USB','IO','WROOM'):print(r[9:])
for r in ledger:
 if r[1]=='Chaud' and r[5]=='Charge_active' and r[6]==1 and r[7] in ('GND','USB5','VBUS'):print(r[7:])
print(len(couples),len(detail))
