"""Repartir des deux cartes routées du lot 88."""
from pathlib import Path
import sys,subprocess,shutil,re,uuid,pcbnew as k
src=Path('../88-impulsion')
if len(sys.argv)==1:
 shutil.copytree(src/"KiCad","KiCad",dirs_exist_ok=True,ignore=shutil.ignore_patterns("*.kicad_prl"))
 for board in ["Protege","Marge"]:subprocess.run([sys.executable,__file__,board],check=True)
 sys.exit(0)
for sub,bomfile,change in [("", "nomenclature.csv",dict(R7="150 0402WGF1500TCE C25082",C4="330p GRM1555C1H331JA01D C76965")),("Marge","nomenclature-Marge.csv",dict(C41="330p GRM1555C1H331JA01D C76965"))]:
 if (sub or "Protege")!=sys.argv[1]:continue
 d=Path('KiCad')/sub
 old={}
 with open(bomfile,'w',encoding='utf-8-sig') as f:
  for line in (src/bomfile).read_text(encoding='utf-8-sig').splitlines():
   t=line.split(';')
   if t[0] in change:
    old[t[0]]=t[1:4];t[1:4]=change[t[0]].split()
   print(';'.join(t),file=f)
 for p in [*d.glob('*.kicad_sch'),*d.glob('*.kicad_sym')]:
  data=p.read_text().replace('P1G-88','P1G-90').replace('88    J4.6','90    J4.6').replace('Verrou 88 uniquement','Verrou 90 uniquement').replace('Principale 88','Principale 90').replace('Révision 88','Révision 90')
  with p.open('w') as f:
   for l in data.splitlines(True):
    for r in change:
     if ('"'+r+'"' in l if sub else r+'_F7"' in l):
      for x,y in zip(old[r],change[r].split()):l=l.replace('"'+x+'"','"'+y+'"')
    f.write(l)
 p=d/('Principal.kicad_pcb' if sub else 'Protege.kicad_pcb')
 b=k.LoadBoard(str(p));cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes()
 def ref(n):return b.FindFootprintByReference(n)
 for r in change:ref(r).SetValue(change[r].split()[0])
 if not sub:
  for t in b.GetDrawings():
   if isinstance(t,k.PCB_TEXT) and t.GetText()=='88':t.SetText('90')
 else:
  def xy(x,y):return k.VECTOR2I(round(x*1e6),round(y*1e6))
  nets={str(n).split('/')[-1]:b.FindNet(str(n)) for n in b.GetNetsByName().keys()}
  removed=[]
  tracks=list(b.GetTracks())
  def route(n,z,points):
   for a,c in zip(points,points[1:]):
    t=next(t for t in tracks if t.GetNetname()==nets[n].GetNetname() and t.GetLayer()==z and {tuple(t.GetStart()),tuple(t.GetEnd())}=={tuple(xy(*a)),tuple(xy(*c))})
    removed.append(t)
  routes=Path('../87-marges/routes.py').read_text()
  exec(routes[routes.index("route('INH'"):])
  exec(routes[:routes.index("route('SYS'")])
  t=k.PCB_VIA(b);t.SetPosition(xy(120.05,73.21));t.SetNet(nets['INH']);t.SetWidth(300000);t.SetDrill(150000);b.Add(t)
  exec(Path('routes.py').read_text())
  for t in removed:b.Remove(t)
  k.ZONE_FILLER(b).Fill(b.Zones())
 k.SaveBoard(str(p),b);cfg.write_bytes(raw)
