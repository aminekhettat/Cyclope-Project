from pathlib import Path
import csv,sys
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def save(p,rows):
 with open(p+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0],delimiter=';',lineterminator='\n')
  w.writeheader()
  w.writerows(rows)
def read(name,n):
 base=name+'H66'
 log=Path(base+'.log').read_text().lower()
 assert 'total elapsed time' in log and not any(s in log for s in ('warning:', 'failed','error:', 'not found'))
 return lire(base,n)
def seuils():
 a=read('seuils',18)
 for r in a:
  i=int(r['corner'])
  t=.001*i
  for x,k,v in [('uvtop','uon',1),('uvtop','uoff',0),('ovtop','ooff',1),('ovtop','orearm',0)]:
   seuil=([1.183,1.2,1.223] if v else [1.076,1.09,1.116])[i+1]
   rt=float(r[x])*(1+t)
   expect=seuil*(1+rt/(1e4*(1-t)))+rt*1e-7*i
   assert abs(r[k]-expect)<2e-6
  r['reprise_5V']=r['orearm']>=5
  r['protection_statique']=r['ooff']<=5.5
 save('seuils',a)
 # Même sans tolérance ni fuite, les rapports admissibles sont disjoints.
 assert 5/1.076>5.5/1.223
 print('Gain minimal reprise 5 V',5/1.076,'gain maximal protection',5.5/1.223)
def analyse():
 seuils()
 a=read('surtension',72)
 for r in a:
  r['hors_service']=r['peak']>5.5
  r['hors_absolu']=r['peak']>12
 save('surtension',a)
 a=read('accord',48)
 for r in a:
  assert r['off0']<.0025 and r['peak']<.5
  r['suspension_OK_6ms']=r['suspend']<=.0025
  r['suspension_OK_8ms5']=r['late']<=.0025
  r['perte_serie_mW']=round(1000*(r['steady']-.0015)*(float(r['vin'])-r['steady']*(.15 if float(r['vin'])>5 else .55)-r['rail']),3)
 save('accord',a)
 for x in ('suspension_OK_6ms','suspension_OK_8ms5'):
  print(x,sum(r[x] for r in a))
 print('Pertes mW',max(r['perte_serie_mW'] for r in a))
 b=read('commande',20)
 save('commande',b)
 for i in range(5):
  for c in ('5e-11','1e-07'):
   z=[x for x in b if int(x['scenario'])==i and x['ce']==c]
   assert len(z)==2
   print(i,c,*[round(max(x[k] for x in z),4) for k in ('startup','peak','enabled','clear','tail','iq')])
if __name__=='__main__':analyse()
def filtre():
 a=read('filtre',30)
 save('filtre',a)
 for c in sorted(set(x['ce'] for x in a)):
  def val(i,k,fn=max):
   return round(fn(x[k] for x in a if x['ce']==c and x['scenario']==str(i)),5)
  print(c,'impulsions',val(2,'peak'),val(3,'peak'),'actif min',val(1,'enabled',min),'retrait',val(1,'clear'),val(1,'tail'),'bloqué',val(4,'enabled'))
if __name__=='__main__':filtre()
