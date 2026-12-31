"""Changer exclusivement R111 et R112 en conservant le routage validé au lot 54."""
from pathlib import Path
import shutil,sys,pcbnew as k
src=Path('../54-reprise/KiCad/Reprise')
dst=Path(sys.argv[1])
shutil.copytree(src,dst,ignore=shutil.ignore_patterns('*.kicad_prl'))
for f in [*dst.glob('*.kicad_sch'),dst/'GEN3.kicad_sym']:
 s=f.read_text().replace('P1G-54','P1G-55').replace('Révision 54','Révision 55')
 if f.name in ('GEN3.kicad_sym','F02.kicad_sch'):
  lines=s.splitlines(keepends=True)
  for i,line in enumerate(lines):
   if '"R111"' in line or '"R112"' in line:
    lines[i]=line.replace('"10k"','"2k2"').replace('C25744','C25879').replace('0402WGF1002TCE','0402WGF2201TCE')
  s=''.join(lines)
 f.write_text(s)
p=dst/'Principal.kicad_pcb'
b=k.LoadBoard(str(p))
for r in ['R111','R112']:
 f=b.FindFootprintByReference(r)
 assert f.GetValue()=='10k'
 f.SetValue('2k2')
k.SaveBoard(str(p),b)
shutil.copyfile(src/'Principal.kicad_pro',dst/'Principal.kicad_pro')
