"""Évaluer la plage du pont en PWM avec AGND et retour réel du diviseur."""
from pathlib import Path
import sys,os,csv,itertools
home=Path.cwd()
base=(home/'../232-courant').resolve()
sys.path.insert(0,str(base))
os.chdir(base)
import charges as h
def matrix(fab,net,s):
 return {r['Port']:r for r in h.read(home/(fab+'-'+net+'-'+s+'-Z'))}
def coins(t,prec):
 # Tolérances à 25 °C et dérives indépendantes, signes défavorables.
 a=abs(t-25)
 for x,y,z,w in itertools.product((-1,1),repeat=4):
  r9=280e3*(1+x*(.001 if prec else .01))*(1+x*a*(25 if prec else 100)*1e-6)
  r10=49900*(1+y*.001)*(1+y*a*25e-6)
  yield r9,r10,.5*(1+z*.01),w*1e-7
data=[];synth=[];changes=[]
for fab in sys.argv[1:] or 'JP':
 for mesh,step in [('Fin',('0.11','0.14')),('Large',('0.16','0.20'))]:
  z={n:matrix(fab,n,s) for n,s in zip(('V33','GND'),step)}
  assert z['GND']['bas']['Plus']=='R10.2' and z['V33']['haut']['Moins']=='R9.1'
  assert z['GND']['agnd']['Plus']=='U3.3'
  for n,s in zip(('V33','GND'),step):
   prev={r['Port']:r for r in h.read(home.parent/'269-supervision'/(fab+'-'+n+'-'+s+'-Z'))}
   for u in ('radio','U81'):
    changes.append([fab,mesh,n,u,float(prev[u][u]),float(z[n][u][u]),float(z[n][u][u])-float(prev[u][u])])
  for key,seq in h.scenarios(fab):
   for j,(d,c,v,m,fail) in enumerate(seq):
    k=(1+.00393*(key[2]-20))*.001
    def drop(n,u):return k*sum(float(z[n][u][p])*i for p,i in c[n].items())
    top=drop('V33','haut')
    ag=drop('GND','agnd')
    bot=drop('GND','bas')
    radio,reset=[drop('V33',u)+drop('GND',u) for u in ('radio','U81')]
    for prec in (0,1):
     vals=[]
     for r9,r10,ref,ib in coins(key[2],prec):
      fb=ag+ref
      vd=fb+(fb-bot)*r9/r10+ib*r9
      out=vd+top
      assert abs((out-top-fb)/r9-(fb-bot)/r10-ib)<1e-17
      ideal=ref*(1+r9/r10)+ib*r9
      vals.append((out,out-ideal))
     lo,hi=min(vals)[0],max(vals)[0]
     delta=[v[1] for v in vals]
     data.append([*key,j,d,mesh,prec,1000*ag,1000*bot,1000*top,1000*min(delta),1000*max(delta),lo,hi,lo-reset,lo-radio,hi-radio,1000*(lo-reset-3.15),1000*(lo-radio-3),1000*(3.6-hi+radio),fail or 'OK'])
  for prec in (0,1):
   for mode in ('Tous','Filtre'):
    sub=[r for r in data if r[0]==fab and r[9]==mesh and r[10]==prec and (mode=='Tous' or r[-1]=='OK')]
    assert len(sub)>0
    synth.append([fab,mesh,prec,mode,len(sub),min(r[14] for r in sub),max(r[15] for r in sub),min(r[16] for r in sub),max(r[17] for r in sub),*[min(r[i] for r in sub) for i in [21,22,23]]])
os.chdir(home)
suffix=''.join(sys.argv[1:])
h.write('Plages'+suffix,'Fab Coin Cu_C Voc_V Cellule_ohm Profil USB_A Phase ms Maille Precision AGND_mV Bas_mV Haut_mV Correction_min_mV Correction_max_mV U3_min_V U3_max_V U81_min_V U4_min_V U4_max_V Marge_reset_mV Marge_basse_mV Marge_haute_mV Statut_H232',data)
h.write('Resume'+suffix,'Fab Maille Precision Cas N Correction_min_mV Correction_max_mV U3_min_V U3_max_V Marge_reset_mV Marge_basse_mV Marge_haute_mV',synth)
h.write('Contacts'+suffix,'Fab Maille Net Port R269_mOhm R272_mOhm Delta_mOhm',changes)
print(len(data),len(data)*16)
