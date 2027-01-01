from pathlib import Path
import sys,os
root=Path.cwd()
os.chdir('../174-horloge')
sys.path.insert(0,str(Path.cwd()))
import modele174 as m
os.chdir(root)
@m.lru_cache(None)
def matrix(net,rev,fine):
 files=sorted(root.glob('217-'+net+'-*.csv'))
 assert len(files)==2
 vals=m.read(files[0 if fine else 1])
 return {i['Port']:{j['Port']:float(i[j['Port']])/1000 for j in vals} for i in vals}
m.matrix=m.c.matrix=matrix
for net,port in [('AL1','io'),('AL2','analogique'),('AVDD','analogique'),('VIN_D','coeur'),('DVDD','coeur'),('BAT','pack')]:
 t=m.read(sorted(root.glob('217-'+net+'-*.csv'))[0])[0]
 m.new[('BAT156' if net=='BAT' else net),port]=float(t[port])*.001
if __name__=='__main__':
 rows=[]
 for r in m.read('../174-horloge/Grille.csv'):
  x,p,a,c,tx,bus=list(r.values())[:6]
  args=(*m.courants(float(x),float(p),float(a),float(c),bus),bus=='ACK',int(tx))
  u=m.point(*args)
  for boucle in (26,40,80):
   before=1000*(float(r['IO0_V'])-2.705)-boucle*m.kf*(.0128+(.08+(2.716/1485 if bus=='ACK' else 0))/2)
   after=1000*(u[6]-2.705)-boucle*u[13]
   rows.append([x,p,a,c,tx,bus,boucle,before,after,after-before,u[11],u[3],u[0],u[10],u[8]])
 m.emit('Grille','XCLK PCLK Activite Charge_pF TX Bus Boucle_mOhm Garde164_mV Garde217_mV Gain_mV ESP_V SYS_V Ibat_A DV0_V AV0_V',rows)
 for b in (26,40,80):
  s=[r for r in rows if r[6]==b]
  print(b,len(s),sum(r[7]>=0 for r in s),sum(r[8]>=0 for r in s),min(r[8] for r in s),min(r[9] for r in s))
