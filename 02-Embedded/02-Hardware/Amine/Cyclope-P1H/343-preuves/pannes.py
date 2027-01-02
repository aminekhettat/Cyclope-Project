"""Rejouer les incidents de lecture puis les erreurs de contenu au jalon H333."""
import contextlib,io,runpy,sys,os,csv,json,tempfile,shutil,errno
from pathlib import Path
from unittest.mock import patch
if not __debug__:raise SystemExit('Assertions obligatoires')
source=Path('../333-angle').resolve()
sys.path.insert(0,str(source))
import verification as v
manifest=list(csv.reader((source/'Empreintes.csv').open(),delimiter=';'))
assert all(v.digest(source/p)==sha for p,sha in manifest if not p.endswith('.kicad_dru'))
assert dict(manifest)['Correction/Cyclope.kicad_pcb']=='670fa682713199bfbe135e81fd806331648118345fcc93c8c890535fec83eff4'
def jalon():
 with contextlib.redirect_stdout(io.StringIO()),patch.object(sys,'argv',['jalon.py']):
  runpy.run_path(str(source/'jalon.py'),run_name='__main__')
def scenarios():
 count=0
 def seal():
  with open('Empreintes.csv','w') as f:csv.writer(f,delimiter=';').writerows(manifest)
 seal()
 jalon()
 for mode in v.modes:
  path=Path('test-reports',mode+'.json')
  entry,=[r for r in manifest if r[0]==str(path)]
  raw=path.read_bytes()
  checks=['source','severite','absent','partiel','delai','lecture']
  checks+=['doublon','feuille','alarme'] if mode=='ERC' else ['unconnected_items','schematic_parity']+([] if mode=='PCBWay' else ['violations','footprint_errors'])
  for cas in checks:
   d=json.loads(raw);hits=[]
   def lecture(p,*args,**kw):
    if p==path and cas in ('delai','lecture'):
     hits.append(cas)
     if cas=='delai':raise TimeoutError()
     raise OSError(errno.EIO,'lecture fictive')
    return normal(p,*args,**kw)
   normal=Path.read_bytes
   if cas=='absent':path.unlink()
   elif cas=='partiel':path.write_bytes(raw[:len(raw)//2])
   elif cas not in ('delai','lecture'):
    if cas=='source':d['source']='etranger'
    elif cas=='severite':d['included_severities']=['error']
    elif cas=='doublon':d['sheets'][2]=d['sheets'][1]
    elif cas=='feuille':d['sheets'].pop()
    elif cas=='alarme':d['sheets'][2]['violations']=[{}]
    else:d[cas]=[{'type':'injecte'}]
    path.write_text(json.dumps(d));entry[1]=v.digest(path);seal()
   expected={'absent':FileNotFoundError,'delai':TimeoutError,'lecture':OSError}.get(cas,AssertionError)
   with patch.object(Path,'read_bytes',lecture):
    try:jalon()
    except expected as exc:
     if cas in ('delai','lecture'):assert hits==[cas]
     if cas=='lecture':assert exc.errno==errno.EIO
     if cas=='absent':assert Path(exc.filename)==path
     if cas=='partiel':assert path.stat().st_size==len(raw)//2
    else:raise AssertionError((mode,cas))
   path.write_bytes(raw);entry[1]=v.digest(path);seal();jalon()
   print(mode,cas,'détecté puis reprise réussie');count+=1
 assert count==37
 with patch.object(sys,'argv',['verification.py']):
  try:v.audit()
  except SystemExit as exc:assert exc.code==1
  else:raise AssertionError('Libération indue')
 print(count,'injections et reprises vérifiées')
with tempfile.TemporaryDirectory() as tmp:
 box=Path(tmp)/'H333';box.mkdir()
 for name in ['Correction','test-reports']:shutil.copytree(source/name,box/name)
 project=box.parent/'227-sda/Liaisons';project.mkdir(parents=True)
 shutil.copyfile(source/'../227-sda/Liaisons/Cyclope.kicad_pro',project/'Cyclope.kicad_pro')
 for entry in manifest:
  if entry[0].endswith('.kicad_dru'):
   path=box/'.local/share/kicad/9.0/Druid-1.2.0'/Path(entry[0]).stem/entry[0]
   path.parent.mkdir(parents=True);path.write_text('# fictif '+entry[0]);entry[1]=v.digest(path)
 base=Path.cwd()
 try:
  os.chdir(box)
  with patch.dict(os.environ,HOME=str(box)):scenarios()
 finally:os.chdir(base)
