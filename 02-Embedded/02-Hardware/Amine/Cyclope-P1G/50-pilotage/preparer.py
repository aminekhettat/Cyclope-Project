from pathlib import Path
import pcbnew as k,shutil,sys,json,subprocess
d=Path(sys.argv[1])
orig=Path('../49-capteur/KiCad/Pilotage')
shutil.copytree(orig,d/'KiCad',dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
p=d/'KiCad/Principal.kicad_pcb'
b=k.LoadBoard(str(p));cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes()
def pt(t):return tuple(round((i-o)*20) for i,o in zip(k.ToMM(t.GetStart()),(79,63)))
depart={'V33':[(219,384),(219,395),(228,326),(213,311)],'CSDA':[(226,304),(230,304),(246,320)],'LED_CMD':[(239,326)],'CMD2':[(183,350),(222,311),(247,311)],'EANA':[(227,316),(186,357),(262,316)],'PCLK':[(246,271),(226,291),(222,295),(218,295)],'MCLK_ESP':[(210,273),(213,276),(224,276),(230,282)],'SIO_C':[(394,369),(419,394)],'BAT_SDA':[(255,354)]}
for t in list(b.GetTracks()):
 if isinstance(t,k.PCB_VIA) and pt(t)==(183,350):continue
 if pt(t) in depart.get(t.GetNetname().split('/')[-1],[]):b.Delete(t)
r=b.FindFootprintByReference("R309");r.Move(k.VECTOR2I(0,32000))
b.FindFootprintByReference('R317').Move(k.VECTOR2I(80000,0))
k.SaveBoard(str(p),b);cfg.write_bytes(raw)
# Variante initiale à 10 kΩ pour l'essai de sensibilité.
if '--initial' not in sys.argv:
 for name in ['F07.kicad_sch','GEN3.kicad_sym']:
  src=p.parent/name
  content=src.read_text().splitlines()
  for i,s in enumerate(content):
   if any('"'+r+'"' in s for r in ['R303','R304']):
    content[i]=s.replace('"10k"','"2k2"').replace('C25744','C25879').replace('0402WGF1002TCE','0402WGF2201TCE')
  src.write_text('\n'.join(content)+'\n')
 for r in ('R303','R304'):b.FindFootprintByReference(r).SetValue('2k2')
 k.SaveBoard(str(p),b);cfg.write_bytes(raw)
