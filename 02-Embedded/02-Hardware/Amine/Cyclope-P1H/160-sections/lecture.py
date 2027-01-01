"""Relever les tensions locales aux instants d’intérêt et préparer la relecture H157."""
from pathlib import Path
import re,csv,hashlib
points={'avant':2900,'io':8900,'av':14900,'pret':20900,'debut':85150,'court':85250,'tard':85450,'fin':85950,'dvoff':88900,'avoff':90900,'repos':93900}
rails=['io','av','dv']
with open('Sequence.csv','w') as f,open('Extremes.csv','w') as g:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 e=csv.writer(g,delimiter=';',lineterminator='\n')
 w.writerow('Cas Point t_us IO_V AV_V DV_V ADC_IO_V ADC_AV_V'.split())
 e.writerow('Cas IO_bas_V AV_bas_V DV_bas_V IO_max_V AV_max_V DV_max_V IO_charge_V AV_charge_V DV_charge_V'.split())
 for prefix in ('','c'):
  for case in ('normal','ouvert','perteio','perteav','pertecore','sansqod'):
   name=prefix+case
   log=Path(name+'.txt').read_text()
   assert log.splitlines()[0]==hashlib.sha256(Path(name+'.cir').read_bytes()).hexdigest()
   assert 'Total elapsed time:' in log and not re.search('ERROR|FAIL|WARNING',log,re.I)
   vals={m[1]:float(m[2]) for m in re.finditer(r'^(\w+): .*?=([-+.0-9eE]+) (?:at|FROM)',log,re.M)}
   assert len(vals)==64
   for key,t in points.items():
    w.writerow([name,key,t,*[vals[n+'_'+key] for n in rails+['adci','adca']]])
   e.writerow([name,*[vals[n+'_'+m] for m in ('bas','haut','charge') for n in rails]])
   if case=='normal':
    assert min(vals['io_bas'],vals['av_bas'])>2.7 and vals['dv_bas']>1.425
    assert max(abs(vals[k]) for k in ('dv_dvoff','av_avoff','io_repos'))<.095
   elif case=='ouvert':assert abs(vals['io_io'])<.095
   else:
    net={'perteio':'io','perteav':'av','pertecore':'dv','sansqod':'io'}[case]
    print(name,net,vals[net+'_debut'],vals[net+'_court'],vals[net+'_tard'])
