"""Lecture hors cible des sorties de compilation, sans conserver d’images dans le dépôt."""
from pathlib import Path
import csv,sys,hashlib
base=Path(sys.argv[1])
def read(path):
 with open(path) as f:return [list(map(str.strip,r)) for r in csv.reader(f) if r and not r[0].startswith('#')]
data=[]
for size in [16,8]:
 folder=base/('b'+str(size))
 f=folder/'esp32_s3_ai_camera_vv.ino'
 flash=Path(str(f)+'.merged.bin')
 if size==16 and (base/'final16.bin').is_file():flash=base/'final16.bin'
 merge=flash.read_bytes()
 assert len(merge)==size*2**20
 for suffix,offset in [('.bin',0x10000),('.bootloader.bin',0),('.partitions.bin',0x8000)]:
  buf=Path(str(f)+suffix).read_bytes()
  assert merge[offset:offset+len(buf)]==buf
 app=Path(str(f)+'.bin').read_bytes()
 assert app[0]==0xe9 and int.from_bytes(app[12:14],'little')==9
 default=read(folder/'partitions.csv')
 custom=read('partitions8.csv' if size==8 else '../52-maintenance/partitions.csv')
 for name,p in [('Arduino',default),('Étude',custom)]:
  a=[row for row in p if row[1]=='app']
  assert len(a)==2 and int(a[0][3],0)==65536
  room=min(int(x[4],0) for x in a)
  assert len(app)<=room
  data.append([size,name,len(app),room,room-len(app),int(p[-1][3],0)+int(p[-1][4],0),hashlib.sha256(app).hexdigest()])
 print(size,len(app),len(merge))
with open('images.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Mio Table Image_octets Slot_octets Marge_octets Fin_table_octets SHA256_application'.split())
 w.writerows(data)
