from pathlib import Path
import pcbnew as k,shutil,sys
d=Path(sys.argv[1])
orig=Path('../40-amortissement/KiCad/Serie')
shutil.copytree(orig,d/'KiCad',dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
p=d/'KiCad/Principal.kicad_pcb'
b=k.LoadBoard(str(p))
cfg=p.with_suffix('.kicad_pro')
raw=cfg.read_bytes()
for t in list(b.GetTracks()):
 n=t.GetNetname().split('/')[-1]
 x,y=k.ToMM(t.GetStart())
 if n=='BAT_SCL' and t.GetLayer()==k.In2_Cu:b.Delete(t)
 if n=='BAT' and t.GetLayer()==k.F_Cu and 83.3<x<85 and y>=74 and y<78.3:b.Delete(t)
exec(Path('ajout.py').read_text())
k.SaveBoard(str(p),b)
cfg.write_bytes(raw)
s=Path('../40-amortissement/extraire.py').read_text().split('for i in range(3):')[0]
s=s.replace("str(Path(sys.argv[1])/'Principal.kicad_pcb')","str(p)")
exec(s.replace('}.get(t.GetLayer(),2)','}.get(t.GetLayer(),5)'))
for pair in ['U102.7 R109.2','R109.2 U4.25','Q401.1 R402.1']:
 a,c=[pads[x] for x in pair.split()];assert a[0]==c[0]
 print('L',*a,*c[1:])
print('L BAT_SCL 494 384 0 507 164 3')
print('L BAT_SCL 507 164 3 580 351 3')
print('R BAT')
