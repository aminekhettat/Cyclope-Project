from pathlib import Path
import pcbnew as k,shutil,sys,json,subprocess
d=Path(sys.argv[1])
orig=Path('../47-inhibition/KiCad/Fenetre')
shutil.copytree(orig,d/'KiCad',dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
p=d/'KiCad/Principal.kicad_pcb'
b=k.LoadBoard(str(p));cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes()
for file in ('F07.kicad_sch','GEN3.kicad_sym'):
 f=p.parent/file
 lines=f.read_text().splitlines()
 for i,l in enumerate(lines):
  if any('"GEN3:'+r+'"' in l or l.startswith('(symbol "'+r+'"') for r in ('R313','R314')):
   if l.startswith('(symbol(lib_id'):
    assert all(lines[j].startswith(('(wire','(label','(global_label')) for j in range(i-4,i))
    lines[i-4:i]=['']*4
   lines[i]=''
 for r in ('A8REF','B4REF'):
  lines=[l.replace('(label "'+r+'"','(global_label "GND"(shape bidirectional)') for l in lines]
 f.write_text('\n'.join(lines)+'\n')
def pt(t):return tuple(round((i-o)*20) for i,o in zip(k.ToMM(t.GetStart()),(79,63)))
for r in ('R313','R314'):b.Delete(b.FindFootprintByReference(r))
for pin in ('9','17'):b.FindFootprintByReference('U302').FindPadByNumber(pin).SetNet(b.FindNet('GND'))
for t in list(b.GetTracks()):
 if t.GetNetname()=='GND' and pt(t) in [(160,318),(163,362)]:b.Delete(t)
def loc(x,y):return k.VECTOR2I(round(79000000+x*50000),round(63000000+y*50000))
b.FindFootprintByReference('R19').SetPosition(loc(136.3,280))
b.FindFootprintByReference('R312').SetPosition(loc(154,284))
depart={
 'CPCLK':[(156,239),(162,239),(172,249)],
 'AVDD':[(142,229),(129,275),(117,275),(142,262)],
 'CMCLK':[(141,187),(149,195),(149,274),(159,284)],
 'BAT_SCL':[(111,253),(104,279),(109,279),(111,281),(136,284),(95,243),(169,284)],
 'CSCL':[(98,256)],'USB_DP':[(139,271)],'DP':[(150,280),(159,289)],
 'GND':[(153,298),(172,317)]}
for t in list(b.GetTracks()):
 name=t.GetNetname().split('/')[-1]
 if name=="CPCLK" and (isinstance(t,k.PCB_VIA) or t.GetLayer()!=k.B_Cu):continue
 if name=='CSCL' and t.GetLayer()!=k.In5_Cu:continue
 if pt(t) in depart.get(name,[]):b.Delete(t)
k.SaveBoard(str(p),b);cfg.write_bytes(raw)
# Symbole local spécialisé pour DIR1=0 et DIR2=1. Les sorties suivent OE_n.
import re
for file in ('F07.kicad_sch','GEN3.kicad_sym'):
 f=p.parent/file
 lines=f.read_text().splitlines()
 for i,l in enumerate(lines):
  if not l.startswith(('(symbol "GEN3:U302"','(symbol "U302"')):continue
  def type_pin(m):
   side,bit=m[1],int(m[2])
   entrant=(side=='A')==(bit>=5)
   return '(pin '+('input' if entrant else 'tri_state')+' line'
  lines[i],n=re.subn(r'\(pin bidirectional line(?=.{0,65}?\(name "([AB])([1-8])")',type_pin,l)
  assert n==16
 f.write_text('\n'.join(lines)+'\n')
