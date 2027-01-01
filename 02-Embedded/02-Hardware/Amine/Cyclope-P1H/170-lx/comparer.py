"""Comparer à courant imposé et créer deux bancs résistifs LTspice."""
import csv
from pathlib import Path
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
def write(p,header,rows):
 with open(p,'w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n')
  w.writerow(header.split());w.writerows(rows)
profiles=[r for r in read('../156-distribution/Conversion.csv') if r['Revision']=='155']
assert len(profiles)==2
geom=read('Controle.csv')
extra=sum(float(b['Surface_mm2'])-float(a['Surface_mm2']) for a,b in zip(geom[:2],geom[2:]))
mass=extra*.035*.00896
write('Masse.csv','Cas H164_g H170_g Marge_g',[[r['Cas'],r['H164_g'],float(r['H164_g'])+mass,50-float(r['H164_g'])-mass] for r in read('../164-diodes/Masse.csv')])
print(extra,mass,extra*1e-6*8.854e-12*4/.00013)
out=[];res={}
for v in [164,170]:
 for n in ('LX1','LX2'):
  a,b=[read(f'T-{v}-{h}-{n}.csv')[0] for h in ('0.01','0.0075')]
  def val(key):return float(b[key])
  if v==164:
   prior=next(r for r in read('../156-distribution/FinLX.csv') if r['Reseau']==n and r['Pas_mm']=='0.0075')
   assert abs(val('R20_mOhm')/float(prior['R_mOhm'])-1)<.0001  # H155 maillé séparément
  print(v,n,*[round(100*(float(a[k])/val(k)-1),4) for k in ('R20_mOhm','Fixe_K_A2','Pic100us_K_A2')])
  for p in profiles:
   rms,peak=map(float,(p['ieffl'],p['bobine']))
   for thickness in [35,28]:
    for temp in [0,20,70]:
     scale=35/thickness
     correction=1+.00393*(temp-20)
     r=val('R20_mOhm')*scale*correction
     if thickness==35 and temp==70:res[v,n]=r
     out.append([v,n,p['Profil'],temp,thickness,r,r*peak,r*rms**2,*[val(k)*rms**2*scale**2*correction/1.1965 for k in ('Fixe_K_A2','Pic100us_K_A2')]])
write('Comparatif.csv','Version Net Profil T_C Epaisseur_um R_mOhm Chute_pic_mV P_mW Fixe_K Pic100us_uniforme_K',out)
for p in profiles:
 lines=['* LX 70C 35um RMS constant 100us puis essai crete separe','.options plotwinsize=0']
 for v in [164,170]:
  lines.extend([f"I{v} 0 a{v} PWL(0 0 1u 0 1.01u {p['ieffl']} 101.01u {p['ieffl']} 101.02u 0 110u 0 110.01u {p['bobine']} 111.01u {p['bobine']} 111.02u 0)",
   f"R{v}a a{v} b{v} {res[v,'LX1']}m",f"R{v}b b{v} 0 {res[v,'LX2']}m",
   f'.meas tran perte{v} AVG V(a{v})*I(R{v}a) FROM 1.01u TO 101.01u',f'.meas tran chute{v} MAX V(a{v}) FROM 110u TO 112u'])
 Path(p['Profil']+'.cir').write_text('\n'.join(lines+['.tran 0 112u 0 20n','.end','']))
