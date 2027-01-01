"""Lecture stricte des quatre essais TI. Ne lance jamais de simulation."""
import re,hashlib,sys
from pathlib import Path
import csv
def read(file):
 s=Path(file).read_text()
 assert 'Total elapsed time:' in s and 'FAIL' not in s.upper()
 assert re.findall(r'^\.step test=(\d+)',s,re.M)==list('0123')
 assert s.count('Direct Newton iteration succeeded')==4
 names=re.findall(r'^\.meas tran (\w+)',Path('conversion.cir').read_text(),re.M)
 assert len(names)==17
 values={}
 for block in s.split('Measurement: ')[1:]:
  k=block.splitlines()[0]
  pairs=re.findall(r'^ +(\d+)\s+([-+.eE\d]+)\s',block,re.M)
  assert [i for i,v in pairs]==list('1234') and k not in values,k
  values[k]=[float(v) for i,v in pairs]
 assert list(values)==names
 return values
if __name__=='__main__':
 assert hashlib.sha256(Path('conversion.cir').read_bytes()).hexdigest()=='41066694237929500ffbdbccbab69c7065ddf71614dbb8cf58dd07d9d641dde6'
 v=read(sys.argv[1] if len(sys.argv)>1 else 'Conversion.txt')
 if len(sys.argv)>1:sys.exit(0)
 result=[]
 for i in range(4):
  assert v['ieffl'][i]>=abs(v['imoyl'][i]) and v['effbat'][i]>=abs(v['moybat'][i])
  result.append([155+i%2,'H07' if i>=2 else 'Capture_TX',*[a[i] for a in v.values()],1000*(v['creux'][i]-3),1000*(3.6-v['haut'][i]),1000*(v['sysbas'][i]-3.016)])
 with open('Conversion.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n')
  w.writerow(('Revision Profil '+' '.join(v)+' Marge_bas_mV Marge_haut_mV Reserve_SYS_avant_ALDO_mV').split())
  w.writerows([[round(x,7) if isinstance(x,float) else x for x in line] for line in result])
