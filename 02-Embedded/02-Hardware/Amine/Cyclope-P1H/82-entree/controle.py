import csv,itertools,sys
from pathlib import Path
def read(n):
 with open(n+'.csv') as f:
  return [{k:float(v) for k,v in x.items()} for x in csv.DictReader(f,delimiter=';')]
def key(r):return tuple(r[k] for k in ('sup','edge','lc','cc','damp'))
data=read('croise')
cases={key(r):r for r in data}
assert len(cases)==len(data)==288
assert set(cases)==set(itertools.product([5.5,9,20],[1e-7,1e-5],[1e-7,5e-7,2e-6],[2e-8,1e-7,2.2e-7,2.64e-7],[0,.47,1,2.2]))
assert max(r['maxstep'] for r in data)<1.001e-8
lt=read('lt')
assert len(lt)>=31 and len({key(r) for r in lt})==len(lt)
with open('ecarts.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['Grandeur','Nombre','Écart_abs_max','Écart_abs_moyen'])
 for k in list(lt[0])[5:-1]:
  errs=[abs(r[k]-cases[key(r)][k]) for r in lt]
  w.writerow([k,len(lt),max(errs),sum(errs)/len(lt)])
with open('bilan.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Vsource Front_us R_ohm N Pic_V Creux_V C36_V UV_V OV_V Montée_V_us Descente_V_us Courant_A TVS_A E_R_uJ Dépassement_tension Dépassement_pente'.split())
 for s,e,d in itertools.product([5.5,9,20],[1e-7,1e-5],[0,.47,1,2.2]):
  group=[r for r in data if (r['sup'],r['edge'],r['damp'])==(s,e,d)]
  def ext(k):return round((min if k in ('low','down') else max)(r[k] for r in group),4)
  voltage=sum(r['peak']>28 or r['cap']>25 or r['en']>6.5 or r['over']>6.5 for r in group)
  slope=sum(r['up']>100 or r['down']< -10 for r in group)
  w.writerow([s,round(e*1e6,1),d,len(group),*[ext(k) for k in 'peak low cap en over up down amp tvs'.split()],round(max(r['heat'] for r in group)*1e6,4),voltage,slope])
if Path('coinsH82.log').is_file():
 sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
 from resultats import lire
 rows=lire('coinsH82',12)
 assert all(r['peak']>5 for r in rows)
 with open('coins.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
filt=read('filtre')
assert len(filt)==len({(r['direct'],key(r)) for r in filt})==144
with open('tri.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Direct_nF Série_nF R_ohm Pic_525_V I_525_A Q_525_uC UV_20_V Pic_C_20_V Pic_20_V Pente_hors_limite_525 Pente_hors_limite_20'.split())
 for p,c,d in itertools.product([0,47e-9],[100e-9,220e-9,1e-6],[1,2.2,4.7]):
  nominal,defaut=([r for r in filt if (r['direct'],r['cc'],r['damp'],r['sup'])==(p,c,d,s)] for s in [5.25,20])
  assert len(nominal)==len(defaut)==4
  def peak(g,k,m=1):return round(max(r[k] for r in g)*m,4)
  def slew(g):return sum(r['up']>100 or r['down']< -10 for r in g)
  w.writerow([round(p*1e9),round(c*1e9),d,peak(nominal,'peak'),peak(nominal,'amp'),peak(nominal,'Q_C',1e6),peak(defaut,'en'),peak(defaut,'cap'),peak(defaut,'peak'),slew(nominal),slew(defaut)])
assert Path('coinsH82.log').is_file() and 'Total elapsed time:' in Path('coinsH82.log').read_text()
assert len(rows)==12 and {int(r['pick']) for r in rows}==set(range(12))
assert max(r['en'] for r in rows)>7.9 and max(r['cap'] for r in rows)>27.5
assert max(abs(r['peak']-cases[key(r)]['peak']) for r in lt)<.04
assert Path('usb.csv').read_bytes()==Path('../80-reprise/usb.csv').read_bytes()
with open('zone.csv') as f:
 zone=list(csv.reader(f,delimiter=';'))[1:]
assert len(zone)==3721 and zone[1860][3:5]==['-0.625','D3']
assert min(float(r[-1]) for r in zone if float(r[3])>0)==.8062
print(len(cases),len(lt),len(filt),len(rows),len(zone))
