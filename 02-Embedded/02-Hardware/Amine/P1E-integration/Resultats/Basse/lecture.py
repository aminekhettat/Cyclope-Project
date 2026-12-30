import struct,glob,os,re
def read(p):
 raw=open(p,'rb').read()
 h=raw.split('Binary:\n'.encode('utf-16le'))[0]
 if len(h)>3000: raise ValueError(raw[:30])
 labels=[l.split()[1] for l in h.decode('utf-16le').split('Variables:')[-1].strip().splitlines() if len(l.split())>1]
 offset=len(h)+16
 fmt="<d"+"f"*(len(labels)-1)
 size=struct.calcsize(fmt)
 a=list(zip(*struct.iter_unpack(fmt,raw[offset:offset+((len(raw)-offset)//size)*size])))
 return dict(zip(labels,[[abs(x)*1e6 for x in a[0]],*a[1:]]))
if __name__=='__main__':
 for p in glob.glob('*.raw'):
  if '.op.' in p:continue
  d=read(p);print(p,round(d['time'][-1],1),[(k,round(float(max(v)),3)) for k,v in d.items() if k.startswith('V')])
