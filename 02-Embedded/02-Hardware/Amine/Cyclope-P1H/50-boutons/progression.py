from pathlib import Path
import struct,re,sys
for n in sys.argv[1:]:
 d=Path(n).read_bytes()
 p=d.index('Binary:\n'.encode('utf-16le'))+16
 s=d[:p].decode('utf-16le')
 k=int(re.search('No. Variables: (\\d+)',s)[1])
 fmt='<d'+(k-1)*'f'
 steps=[]
 last=0
 for row in struct.iter_unpack(fmt,d[p:len(d)-(len(d)-p)%struct.calcsize(fmt)]):
  t=abs(row[0])
  if t<last:steps.append(last)
  prev,last=last,t
 print(Path(n).stem,len(steps),last,last-prev)
