from pathlib import Path
import pcbnew as k,shutil,sys,json,subprocess
d=Path(sys.argv[1])
orig=Path('../48-references/KiCad/Synchro')
shutil.copytree(orig,d/'KiCad',dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
p=d/'KiCad/Principal.kicad_pcb'
b=k.LoadBoard(str(p));cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes()
def pt(t):return tuple(round((i-o)*20) for i,o in zip(k.ToMM(t.GetStart()),(79,63)))
def loc(x,y):return k.VECTOR2I(round(79000000+x*50000),round(63000000+y*50000))
f=p.parent/'F07.kicad_sch'
lines=f.read_text().splitlines()
for pin,a,c in [('7','RESET_ESP','PWDN'),('8','PWDN','RESET_ESP'),('14','CPWDN','CRST'),('15','CRST','CPWDN')]:
 i,=[j for j,l in enumerate(lines) if l.startswith('(global_label "'+a+'"') and ('(at 171.45 ' in l or '(at 237.49 ' in l) and j+1=={'7':204,'8':206,'14':217,'15':219}[pin]]
 lines[i]=lines[i].replace(a,c)
 pad=b.FindFootprintByReference('U302').FindPadByNumber(pin)
 assert pad.GetNetname()==a
 pad.SetNet(b.FindNet(c))
f.write_text('\n'.join(lines)+'\n')
for r,x,y in [('R19',135.8,280),('R312',154,287)]:b.FindFootprintByReference(r).SetPosition(loc(x,y))
depart={'USB_DP':[(130,280)],'DP':[(147,280),(156,289)],'BAT_SDA':[(85,253),(89,249),(79,259)],'CSDA':[(86,262),(86,265)],'CHS':[(134,231),(134,237),(157,260)],'GND':[(109,316),(97,314),(107,314),(154,294),(154,299),(172,317),(120,298),(124,294)],'CMCLK':[(147,262),(157,272)],'BAT_SCL':[(86,243),(108,271),(111,268),(108,279),(104,279)],'AVDD':[(115,275),(118,272)]}
for t in list(b.GetTracks()):
 if pt(t) in depart.get(t.GetNetname().split('/')[-1],[]):b.Delete(t)
k.SaveBoard(str(p),b);cfg.write_bytes(raw)
# Variante initiale à 10 kΩ pour l'essai de sensibilité.
if '--initial' not in sys.argv:
 for name in ['F07.kicad_sch','GEN3.kicad_sym']:
  src=p.parent/name
  content=src.read_text().splitlines()
  for i,s in enumerate(content):
   if any('"'+r+'"' in s for r in ['R305','R306']):
    content[i]=s.replace('"10k"','"2k2"').replace('C25744','C25879').replace('0402WGF1002TCE','0402WGF2201TCE')
  src.write_text('\n'.join(content)+'\n')
 for r in ('R305','R306'):b.FindFootprintByReference(r).SetValue('2k2')
 k.SaveBoard(str(p),b);cfg.write_bytes(raw)
