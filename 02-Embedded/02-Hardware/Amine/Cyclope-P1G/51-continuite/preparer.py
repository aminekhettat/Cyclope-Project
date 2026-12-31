from pathlib import Path
import pcbnew as k,shutil,sys,json,subprocess
d=Path(sys.argv[1])
orig=Path('../50-pilotage/KiCad/Commandes')
shutil.copytree(orig,d/'KiCad',dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
p=d/'KiCad/Principal.kicad_pcb'
b=k.LoadBoard(str(p));cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes()
def pt(t):return tuple(round((i-o)*20) for i,o in zip(k.ToMM(t.GetStart()),(79,63)))
def loc(x,y):return k.VECTOR2I(round(79000000+x*50000),round(63000000+y*50000))
r=b.FindFootprintByReference('R403')
r.SetOrientationDegrees(r.GetOrientationDegrees()+90)
r.SetPosition(loc(557.5,152))
tp=b.FindFootprintByReference("TP12");tp.Flip(tp.GetPosition(),k.FLIP_DIRECTION_LEFT_RIGHT);tp.SetPosition(loc(35,303))
b.FindFootprintByReference("TP10").SetPosition(loc(560,185))
for t in list(b.GetTracks()):
 if t.GetNetname().endswith("USB5") and pt(t) in [(560,170),(560,178)]:b.Delete(t)
 elif t.GetNetname().endswith("VBUS") and pt(t) in [(525,133),(556,133)]:b.Delete(t)
 elif t.GetNetname().endswith("UART_RX") and pt(t) in [(561,130),(566,135)]:b.Delete(t)
k.SaveBoard(str(p),b);cfg.write_bytes(raw)
# Appliquer aussi le minimum d'isolement aux futures classes de nets.
config=json.loads(raw)
config["board"]["design_settings"]["rules"]["min_clearance"]=.1
cfg.write_text(json.dumps(config,indent=2)+'\n')
for feuille in p.parent.glob('*.kicad_sch'):
 s=feuille.read_text()
 assert '(rev "P1G-28")' in s
 feuille.write_text(s.replace('(rev "P1G-28")','(rev "P1G-51")').replace('Révision 28','Révision 51'))
