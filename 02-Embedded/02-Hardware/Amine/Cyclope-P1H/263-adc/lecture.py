"""Potentiels relatifs à U1.41. Le pont ADC est résolu en charge sur les deux ports simultanément."""
import csv,sys,re,hashlib
from pathlib import Path
from itertools import product
import numpy as np
from functools import lru_cache
sys.path.insert(0,'../232-courant')
import charges as h
def read(p):
 with open(p+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def save(n,header,rows):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(header.split())
  for r in rows:
   assert len(r)==len(header.split());w.writerow(r)
root=Path('../227-sda/Liaisons')
sch=''.join(p.read_text() for p in root.glob('F*.kicad_sch'))
pcb=(root/'Cyclope.kicad_pcb').read_text()
parts=[]
for ref,val,lcsc in [('R'+str(i),'10k','C25744') for i in [35,37,36,26]]+[('R17','34k8 0.1%','C852732'),('R16','10k 0.1%','C190095'),('R4','24k9 0.1%','C852664')]:
 pattern='property "Reference" "'+ref+'"'
 a,=[s[:660] for s in sch.split(pattern)[1:] if 'property "LCSC"' in s[:500]]
 b,=pcb.split(pattern)[1:]
 assert 'property "Value" "'+val+'"' in a and 'property "LCSC" "'+lcsc+'"' in a
 assert 'property "Value" "'+val+'"' in b[:600]
 parts.append([ref,val,lcsc])
save('References','Ref Valeur LCSC',parts)
@lru_cache(None)
def matrix(fab,net):
 p=fab+'-'+net+'-Z'
 data=read(p) if Path(p+'.csv').exists() else read('../232-courant/'+h.source(fab,net)+'-Z')
 return {v['Port']:{u['Port']:float(v[u['Port']])*.001 for u in data} for v in data}
h.matrix=matrix
configs={'H227':(10000,.01),'H165':(24900,.001),'R17':(34800,.001)}
nets=['AL1','AL2'];sense=['senseIO','senseAV'];gnd=['gIO','gAV'];ports=['io','analogique']
rows=[];codes=[];diff=[];circuit=['* H263 ADC, equivalent lineaire a deux ports','.options reltol=1e-8 plotwinsize=0'];checks=[]
for fab in ('J','P'):
 for n in nets+['GND']:
  for r in read('../232-courant/'+h.source(fab,n)+'-Z'):
   p=r['Port'];z=matrix(fab,n)[p][p]*1000
   diff.append([fab,n,p,r[p],z,z-float(r[p])])
 for name,phase in [('Repos',(1,.005,0,0,0,0,0,0)),('Capture',h.profiles['Capture_TX'][1]),('Pointe',h.profiles['Capture_TX'][3])]:
  c,v,m,f=h.solve(fab,70,3.7,.14,'Capture_TX',phase,0)
  k=1.1965
  def z(n,p,q):return k*matrix(fab,n)[p][q]
  def dc(n,p):return sum(z(n,p,q)*i for q,i in c[n].items())
  rp=np.diag([z(n,p,p) for n,p in zip(nets,sense)])
  rg=np.array([[z('GND',p,q) for q in gnd] for p in gnd])
  re0=np.array([z('GND','esp',q) for q in gnd])
  top0=np.array([dc(n,p) for n,p in zip(nets,sense)])
  bottom0=np.array([dc('GND',p) for p in gnd])
  esp0=dc('GND','esp')
  for source in (2.716,2.800,2.884,2.987):
   for cfg,(rt,tol) in configs.items():
    samples=[]
    for a,b in product([-1,1],repeat=2):
     rt1=rt*(1+a*tol);rb1=10000*(1+b*tol)
     I=np.linalg.solve((rt1+rb1)*np.eye(2)+rp+rg,source-top0-bottom0)
     top=source-top0-rp@I
     bottom=bottom0+rg@I
     esp=esp0+re0@I
     adc=bottom+rb1*I-esp
     assert max(abs(adc-(top-rt1*I-esp)))<1e-10
     samples.append(adc)
     for i,n in enumerate(nets):
      pin=source-dc(n,ports[i])-z(n,ports[i],sense[i])*I[i]
      rows.append([fab,name,cfg,source,n,a,b,I[i]*1e6,1000*(source-top[i]),bottom[i]*1000,esp*1000,adc[i]*1000,1000*(adc[i]*(1+rt/10000)-pin),pin*1000])
     if source in (2.716,2.884) and (a,b)==(-1,1):
      nn=len(checks)//2
      for i in (0,1):
       t=str(nn)+'x'+str(i)
       j=str(nn)+'x'+str(1-i)
       circuit.extend([f'Ve{t} e{t} 0 {source-top0[i]-bottom0[i]}',f'R{t} e{t} v{t} {rt1+rb1+rp[i,i]+rg[i,i]}',f'H{t} v{t} 0 Ve{j} {-rg[i,1-i]}',f'B{t} a{t} 0 V={bottom0[i]-esp0}-({rb1+rg[i,i]-re0[i]})*I(Ve{t})-({rg[i,1-i]-re0[1-i]})*I(Ve{j})',f'.save V(a{t})',f'.meas tran adc{t} FIND V(a{t}) AT=1u'])
       checks.append(['adc'+t,fab,name,cfg,source,nets[i],adc[i]])
    for i,n in enumerate(nets):
     lo,hi=np.min(samples,axis=0)[i],np.max(samples,axis=0)[i]
     codes.append([fab,name,cfg,source,n,lo*1000,hi*1000,750-hi*1000,1400-hi*1000])
save('Ecarts','Cuivre Net Port R232_mOhm R263_mOhm Delta_mOhm',diff)
save('Points','Cuivre Phase Pont Source_V Rail Haut_signe Bas_signe Pont_uA Chute_prise_mV Masse_pont_mV Masse_ESP_mV GPIO_mV Erreur_entree_interrupteur_mV Entree_interrupteur_mV',rows)
save('Bornes','Cuivre Phase Pont Source_V Rail GPIO_min_mV GPIO_max_mV Marge_750_mV Marge_1400_mV',codes)
save('Attendus','Mesure Cuivre Phase Pont Source_V Rail Calcul_V',checks)
assert len(checks)==72
Path('Prises.cir').write_text('\n'.join(circuit+['.tran 0 2u 0 100n','.end'])+'\n')
