"""Contrôle des 48 mesures LTspice et du modèle de chute en régime établi."""
from pathlib import Path
import math,csv,re,sys
version=len(sys.argv)>1 and sys.argv[1]=='elargi'
al1,dov=.160907096,.073245104
if version:
 with open('Comparaison.csv') as f:
  nets={(r['Net'],r['Port']):float(r['R157_mOhm'])/1000 for r in csv.DictReader(f,delimiter=';')}
 al1,dov=nets['AL1','io'],nets['DOVDD','io']
result=[]
for name in ['nominal','limite','courte','ouvert']:
 s=Path(('bis_' if version else '')+name+'.txt').read_text()
 assert 'Total elapsed time:' in s and not re.search('ERROR|FAIL',s,re.I)
 v={m[1]:float(m[2]) for m in re.finditer(r'^(\w+): .*?(?:=| AT )([-+.0-9eE]+)(?: at .*| FROM .*|)$',s,re.M) if m[1] not in ['Options']}
 assert len(v)==12,(name,v)
 first=v.pop('upio',None)
 if name=='ouvert':
  assert first is None and v.pop('absence')==0 and 1.35<v['sensei']<1.5
 else:
  assert first<.007<v['upa']<.013<v['upd']<.014
  k=1 if name=='nominal' else 1.1965
  f={'nominal':.08,'limite':.2942,'courte':.094144}[name]
  ref=2.8 if k==1 else 2.716
  node=(ref-.024*k*al1)/(1+k*al1/20000)
  estimate=node-.024*.175-.006*k*(dov+.013722623)-f*(.006+.064/2)
  assert abs(estimate-v['mini'])<.0002,(estimate,v['mini'])
 assert max(abs(v[x]) for x in ('outi','outa','outd'))<.01
 result.append([name,first,*[v[x] for x in 'upa upd mini mina mind maxd sensei sensea outi outa outd'.split()],min(v['mini']-2.7,v['mina']-2.6,v['mind']-1.425,1.575-v['maxd'])>=0])
with open('Rails_bis.csv' if version else 'Rails.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Cas IO_s A_s D_s IO_min_V A_min_V D_min_V D_max_V ADC_IO_V ADC_A_V IO_off_V A_off_V D_off_V Filtre_charge'.split())
 w.writerows(result)
