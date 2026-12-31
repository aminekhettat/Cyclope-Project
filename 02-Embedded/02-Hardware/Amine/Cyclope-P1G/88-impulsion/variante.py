"""Repartir des deux cartes routées du lot 87."""
from pathlib import Path
import sys,subprocess,shutil,re,uuid,pcbnew as k
src=Path('../87-marges')
if len(sys.argv)==1:
 shutil.copytree(src/"KiCad","KiCad",dirs_exist_ok=True,ignore=shutil.ignore_patterns("*.kicad_prl"))
 for board in ["Protege","Marge"]:subprocess.run([sys.executable,__file__,board],check=True)
 sys.exit(0)
for sub,bomfile,change in [('', 'nomenclature.csv',dict(R27='330 0603WAF3300T5E C23138',C4='1n GRM1555C1H102JA01D C76947')),('Marge','nomenclature-Marge.csv',dict(R42='10k 0402WGF1002TCE C25744',C41='1n GRM1555C1H102JA01D C76947',C42='3n3 GRM1555C1H332JE01D C1518207'))]:
 if (sub or "Protege")!=sys.argv[1]:continue
 d=Path('KiCad')/sub
 old={}
 with open(bomfile,'w',encoding='utf-8-sig') as f:
  for line in (src/bomfile).read_text(encoding='utf-8-sig').splitlines():
   t=line.split(';')
   if t[0] in change:
    old[t[0]]=t[1:4];t[1:4]=change[t[0]].split()
   if not sub and t[0]=='R27':t[4]='Resistor_SMD:R_0603_1608Metric'
   print(';'.join(t),file=f)
 for p in [*d.glob('*.kicad_sch'),*d.glob('*.kicad_sym')]:
  data=p.read_text().replace('P1G-87','P1G-88').replace('87    J4.6','88    J4.6').replace('Verrou 87 uniquement','Verrou 88 uniquement').replace('Principale 87','Principale 88').replace('Révision 87','Révision 88')
  with p.open('w') as f:
   for l in data.splitlines(True):
    for r in change:
     if ('"'+r+'"' in l if sub else r+'_F7"' in l):
      for x,y in zip(old[r],change[r].split()):l=l.replace('"'+x+'"','"'+y+'"')
    if not sub and 'R27_F7' in l:l=l.replace('R_0402_1005Metric','R_0603_1608Metric')
    f.write(l)
 p=d/('Principal.kicad_pcb' if sub else 'Protege.kicad_pcb')
 b=k.LoadBoard(str(p));cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes()
 def ref(n):return b.FindFootprintByReference(n)
 for r in change:ref(r).SetValue(change[r].split()[0])
 if not sub:
  for t in b.GetDrawings():
   if isinstance(t,k.PCB_TEXT) and t.GetText()=='87':t.SetText('88')
  r=ref('R27')
  fp=k.FootprintLoad('/usr/share/kicad/footprints/Resistor_SMD.pretty','R_0603_1608Metric')
  fp.SetFPID(k.LIB_ID('Resistor_SMD','R_0603_1608Metric'))
  b.Add(fp);fp.SetPath(r.GetPath());fp.SetReference('R27');fp.SetValue('330')
  fp.SetPosition(r.GetPosition()+k.VECTOR2I(100000,-120000))
  fp.Reference().SetVisible(False);fp.Value().SetVisible(False)
  for pad in fp.Pads():pad.SetNet(r.FindPadByNumber(pad.GetNumber()).GetNet())
  for t in b.GetTracks():
   if t.GetNetname()=="/SHUNT" and t.GetEnd()==k.VECTOR2I(124900000,94050000):t.SetEnd(k.VECTOR2I(125325000,94050000))
  for t in list(b.GetTracks()):
   if t.GetNetname()=="/SYS" and t.GetStart()==k.VECTOR2I(126750000,94450000) and t.GetEnd()==k.VECTOR2I(125050000,92750000):
    a=k.VECTOR2I(126750000,94450000);c=k.VECTOR2I(125050000,92750000)
    t.SetStart(k.VECTOR2I(126750000,94150000));t.SetEnd(k.VECTOR2I(125350000,92750000))
    for i,j in [(a,t.GetStart()),(t.GetEnd(),c)]:
     u=k.PCB_TRACK(b);u.SetWidth(160000);u.SetLayer(0);u.SetNet(t.GetNet());u.SetStart(i);u.SetEnd(j);b.Add(u)
  b.Remove(r);del r,pad,fp
 if not sub:k.ZONE_FILLER(b).Fill(b.Zones())
 k.SaveBoard(str(p),b);cfg.write_bytes(raw)
