"""Comparaison à scénario et courant imposé identiques côté charges."""
from thermique import *
vias={r['Reseau']:r for r in rows('Vias.csv')}
loads=rows('Courants.csv')
loss=rows('Pertes.csv')
lt=rows('Conversion.csv')
boards={rev:sections(folder+'KiCad/Cyclope.kicad_pcb') for rev,folder in [('155','../155-serigraphie/'),('156','')]}
lines=[]
for case in data:
 net,t=case['Reseau'],case['Trajet']
 if net=='BAT156':continue
 lx=net in ('LX1','LX2')
 usb=net in ('USB5','VBUS','CHGLED','VRTC','LED_A') or t=='prise'
 mode='Charge_active' if usb else 'Capture_TX'
 line=[net,t,case['Source'],case['Charge'],'LTspice plateau' if lx else mode]
 for rev in boards:
  if lx:
   m=next(r for r in lt if r['Revision']==rev and r['Profil']==mode)
   avg,eff,peak=[float(m[x]) for x in ('imoyl','ieffl','bobine')]
   lim,dt=check(boards[rev][net][0]/.0254**2,eff)
   r=1000*wire(net,t)*1.1965
  else:
   x=next(r for r in loss if r['Revision']==rev and r['Coin']=='Bas' and r['Profil']==mode and r['Reseau']==net and r['Trajet']==t)
   name=net+'.'+t if net in ('VSYS','GND','DOVDD','V33') else net
   if net in ('CHGLED','VRTC','LED_A'):name='LED'
   assert x['Port_A']==('1.0' if usb else '0') or (usb and name=='LED')
   avg=float(next(r for r in loads if r['Revision']==rev and r['Coin']=='Bas' and r['Profil']==mode and r['Branche']==name and r['Port_A']==x['Port_A'])['Moy_A'])
   eff,peak,r=[float(x[a]) for a in ('Eff_A','Pic_A','R_mOhm')]
   lim=float(x['I10_A']) if x['I10_A'] else None
  line.extend([vias.get(net,{}).get('H'+rev,0),avg,eff,peak,r,r*peak,eff**2*r,None if lim is None else lim-eff])
 lines.append(line)
assert len(lines)==27
table('Bilan','Reseau Trajet Source Charge Cas '+' '.join(key+rev for rev in boards for key in 'Vias Moy_A Eff_A Pic_A R70_mOhm Pic_mV P_mW Reserve10_A'.split()),lines)
