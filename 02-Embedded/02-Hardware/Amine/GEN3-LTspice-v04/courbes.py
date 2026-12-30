from pathlib import Path
import struct,sys,re
def lecture(p):
 with open(p,'rb') as f:
  h=f.read(4096).split('Binary:\n'.encode('utf-16le'))[0]
  labels=[s.split()[1] for s in h.decode('utf16').split('Variables:')[-1].splitlines() if s.strip()]
  fmt=struct.Struct('<d'+str(len(labels)-1)+'f')
  f.seek(len(h)+16)
  while b:=f.read(fmt.size*4096):
   yield from fmt.iter_unpack(b[:len(b)//fmt.size*fmt.size])
if __name__=='__main__':
 for p in sys.argv[1:]:
  h=open(p,'rb').read(4096).split('Binary:\n'.encode('utf-16le'))[0]
  print(h.decode('utf16').split('Variables:')[-1])
  t=0
  for r in lecture(p):
   if abs(r[0])>=t:
    print(round(t*1e6),*[round(x,3) for x in r[1:]])
    t+=.0002
   if abs(r[0])<1e-8 and t>.001:break
