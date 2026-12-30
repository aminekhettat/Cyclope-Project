import glob,struct,re
for p in glob.glob('calculs/*/*.raw'):
 if '.log.' in p or '.op.' in p or not ('commutation' in p or 'Marges' in p):continue
 with open(p,'rb') as f:
  h=f.read(4096).split('Binary:\n'.encode('utf-16le'))[0]
  n=int(re.search('Variables: +([0-9]+)',h.decode('utf16'))[1])
  z=8+(n-1)*4;pos=len(h)+16;f.seek(0,2);f.seek(pos+((f.tell()-pos)//z-1)*z);print(p,struct.unpack('<d%df'%(n-1),f.read(z))[:3])
