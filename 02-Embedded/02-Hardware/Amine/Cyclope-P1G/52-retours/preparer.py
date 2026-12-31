from pathlib import Path
import pcbnew as k,shutil,sys,json,subprocess
d=Path(sys.argv[1])
orig=Path('../51-continuite/KiCad/Continuite')
shutil.copytree(orig,d/'KiCad',dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
p=d/'KiCad/Principal.kicad_pcb'
b=k.LoadBoard(str(p));cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes()
def pt(t):return tuple(round((i-o)*20) for i,o in zip(k.ToMM(t.GetStart()),(79,63)))
def loc(x,y):return k.VECTOR2I(round(79000000+x*50000),round(63000000+y*50000))
for t in list(b.GetTracks()):
 if t.GetNetname()=='VBUS' and t.GetLayer()==k.In4_Cu and pt(t)==(679,136):b.Delete(t);continue
 if t.GetLayer()==k.In5_Cu and t.GetNetname().endswith("GATE") and pt(t) in [(759,105),(713,151)]:b.Delete(t);continue
 if t.GetNetname().endswith("UART_RX") and pt(t)==(685,145):b.Delete(t);continue
k.SaveBoard(str(p),b);cfg.write_bytes(raw)
for f in p.parent.glob('*.kicad_sch'):
 s=f.read_text()
 assert 'P1G-51' in s
 f.write_text(s.replace('P1G-51','P1G-52').replace('Révision 51','Révision 52'))
