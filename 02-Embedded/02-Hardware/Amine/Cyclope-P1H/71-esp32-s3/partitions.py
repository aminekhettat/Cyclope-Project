"""Conserver NVS, otadata et la capacité des journaux, sans écriture sur une cible."""
import csv,hashlib,subprocess,sys,tempfile
from pathlib import Path
gen=Path(sys.argv[1])
assert hashlib.sha256(gen.read_bytes()).hexdigest()=='bb711aa9e03a2fb8cd1ae2bc6c2abb8c5536b5dd553a0fecf01cf4cc03bbd617'
def read(p):
 with open(p) as f:return [list(map(str.strip,r)) for r in csv.reader(f) if r and not r[0].startswith('#')]
def num(v):
 return int(v[:-1])*dict(K=1024,M=1024**2)[v[-1]] if v[-1] in 'KM' else int(v,0)
def check(path,size):
 original=read(path)
 before=0
 for name,_,_,start,length,flags in original:
  assert before<=num(start) and num(start)%4096==num(length)%4096==0
  before=num(start)+num(length)
  assert before<=size*2**20
 with tempfile.TemporaryDirectory() as tmp:
  b=Path(tmp)/'p.bin'
  subprocess.run([sys.executable,gen,'--flash-size',f'{size}MB',path,b],check=True)
  rev=Path(tmp)/'retour.csv'
  subprocess.run([sys.executable,gen,b,rev],check=True)
  def key(row):return row[0],num(row[3]),num(row[4])
  assert list(map(key,original))==list(map(key,read(rev)))
  print(size,hashlib.sha256(b.read_bytes()).hexdigest(),size*2**20-before)
src=Path('../52-maintenance/partitions.csv')
check(src,16)
small=read(src)
offset=0x10000
for row in small[2:]:
 row[3]=hex(offset)
 if row[1]=='app':row[4]=hex(0x380000)
 offset+=num(row[4])
target=Path('partitions8.csv')
with target.open('w') as f:
 f.write('# Name, Type, SubType, Offset, Size, Flags\n')
 csv.writer(f,lineterminator='\n').writerows(small)
check(target,8)
# Deux variantes conservant un espace de diagnostic de plantage. L'option
# équilibrée conserve aussi la taille SPIFFS du profil Arduino par défaut.
for size,slot,fs,name in [(16,0x600000,True,'diagnostic16'),(8,0x380000,False,'diagnostic8'),(8,0x2e0000,True,'complet8')]:
 rows=read(src)
 for x in rows[2:4]:x[4]=hex(slot)
 rows.append(['coredump','data','coredump','','0x40000',''])
 if fs:rows.append(['spiffs','data','spiffs','','0x160000',''])
 offset=0x10000
 for x in rows[2:]:
  x[3]=hex(offset);offset+=num(x[4])
 target=Path(name+'.csv')
 with target.open('w') as f:
  f.write('# Name, Type, SubType, Offset, Size, Flags\n')
  csv.writer(f,lineterminator='\n').writerows(rows)
 print(name)
 check(target,size)
