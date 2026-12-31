from pathlib import Path
import pcbnew as k,shutil,sys,json,subprocess
d=Path(sys.argv[1])
orig=Path('../44-commutation/KiCad/Retour')
shutil.copytree(orig,d/'KiCad',dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
p=d/'KiCad/Principal.kicad_pcb'
b=k.LoadBoard(str(p));cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes()
for t in list(b.GetTracks()):
 def point(p):return tuple(round((i-o)*20) for i,o in zip(k.ToMM(p),(79,63)))
 name=t.GetNetname().split('/')[-1]
 if isinstance(t,k.PCB_VIA):continue
 if name=="RUN_EN" and t.GetLayer()==k.In5_Cu and point(t.GetStart()) in [(763,159),(763,129),(818,74)]:b.Remove(t)
 if name=="UART_RX" and t.GetLayer()==k.In4_Cu and point(t.GetStart()) in [(743,145),(756,132)]:b.Remove(t)
 if name=="GND" and t.GetLayer()==k.B_Cu and point(t.GetStart()) in [(673,140),(687,140)]:b.Remove(t)
 if name=='GATE' and t.GetLayer()==k.F_Cu and point(t.GetStart()) in [(596,107),(611,92),(596,119)]:b.Remove(t)
 if name=='PG_N' and t.GetLayer()==k.In2_Cu and point(t.GetStart()) in [(689,99),(667,121),(667,128)]:b.Remove(t)
k.SaveBoard(str(p),b);cfg.write_bytes(raw)
