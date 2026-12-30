import glob,struct,re
for p in glob.glob('calculs/*/*.raw'):
 if '/serie/' in p or '/detail/' in p:continue
 if '.log.' in p or '.op.' in p or '.log.' in p:continue
 with open(p,'rb') as f:
  h=f.read(4096).split('Binary:\n'.encode('utf-16le'))[0]
  if len(h)>=4096:continue
  n=int(re.search('Variables: +([0-9]+)',h.decode('utf16'))[1])
  f.seek(len(h)+16)
  fmt=struct.Struct('<d'+str(n-1)+'f')
  b=f.read()
  if len(b)<fmt.size:continue
  a=abs(fmt.unpack_from(b,(len(b)//fmt.size-1)*fmt.size)[0])
  print(p,round(a*1e6,3),'us',sum(t[0]==0 for t in fmt.iter_unpack(b[:len(b)//fmt.size*fmt.size])))
