from examiner import *
import uuid,re
dest=Path('Traverse')
essai.dest=dest
def faire():
 text=(base/file).read_text()
 assert '(net 3 "AL1")' in text
 sup=[]
 def enlever(m):
  s=m[0]
  if '(net 3)' not in s:return s
  if s.startswith('\n\t(via'):
   if '(at 82.6 65.05)' not in s:return s
  elif not ('(layer "B.Cu")' in s and float(re.search(r'\(start (\S+)',s)[1])<83 and float(re.search(r'\(start (\S+)',s)[1])>80.6):return s
  sup.append(s)
  return ''
 text=re.sub(r'\n\t\((?:segment|via)\n.*?\n\t\)',enlever,text,flags=re.S)
 assert sum('(via' in s for s in sup)==1 and len(sup)==5,len(sup)
 joins=[(79.65,64.0),(80.26,63.39),(82.60,63.39),(83.06,63.85),(83.85,63.85)]
 for i,(p,q,w) in enumerate(zip(joins,joins[1:],[.16,.16,.16,.40])):
  key=uuid.uuid5(uuid.NAMESPACE_URL,'H178'+str(i))
  pos=text.index('\n\t(segment\n')
  text=text[:pos]+f'\n\t(segment (start {p[0]} {p[1]}) (end {q[0]} {q[1]}) (width {w}) (layer "F.Cu") (net 3) (uuid "{key}"))'+text[pos:]
 with tempfile.TemporaryDirectory() as d:
  cp=Path(d)/'pcb'
  shutil.copytree(base,cp)
  (cp/file).write_text(text)
  b=k.LoadBoard(str(cp/file))
  b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones())
  k.SaveBoard(str(cp/file),b)
  shutil.copytree(base,dest,dirs_exist_ok=True);shutil.copy(cp/file,dest/file)
if __name__=='__main__':
 if sys.argv[1]=='carte':faire()
 else:essai.check(sys.argv[1])
