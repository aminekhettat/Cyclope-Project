import struct,pathlib
for p in pathlib.Path('.').glob('*/F*raw'):
 if not p.with_suffix('.log').exists() or 'Total elapsed time' in p.with_suffix('.log').read_text(encoding='latin1'):continue
 d=p.read_bytes().split('Binary:\n'.encode('utf-16le'))[-1]
 if len(d)>64:print(p,len(d),struct.unpack_from('d',d,len(d)//64*64-64))
