from pathlib import Path
import pcbnew as k,shutil,sys,json,subprocess
d=Path(sys.argv[1])
orig=Path('../41-arret/KiCad/Arret')
shutil.copytree(orig,d/'KiCad',dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
p=d/'KiCad/Principal.kicad_pcb'
from charge import simplifier
b=k.LoadBoard(str(p));cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes();simplifier(p.parent,b,k);k.SaveBoard(str(p),b);cfg.write_bytes(raw)
s=Path('../40-amortissement/extraire.py').read_text().split('for i in range(3):')[0]
s=s.replace("str(Path(sys.argv[1])/'Principal.kicad_pcb')","str(p)")
exec(s.replace('}.get(t.GetLayer(),2)','}.get(t.GetLayer(),5)'))
subprocess.run(['kicad-cli','pcb','drc','--format','json','-o',d/'avant.json',p],check=True,stdout=subprocess.DEVNULL)
nodes={}
for f in b.GetFootprints():
 for pad in f.Pads():nodes[pad.m_Uuid.AsString()]=pads[f.GetReference()+'.'+pad.GetNumber()]
for t in b.GetTracks():
 z={k.F_Cu:0,k.B_Cu:1,k.In2_Cu:3,k.In5_Cu:4}.get(t.GetLayer(),2)
 nodes[t.m_Uuid.AsString()]=(net(t),*xy(t.GetStart()),z)
for delta in json.loads((d/'avant.json').read_text())['unconnected_items']:
 a,c=[nodes[q['uuid']] for q in delta['items']]
 assert a[0]==c[0]
 if a[0]=='BQ_ILIM':print('L BQ_ILIM 660 125 3 632 57 3');continue
 if a[0]=='CHG_N':print('L CHG_N 657 58 3 528 124 3');continue
 if a[0]=='PG_N':print('L PG_N 701 53 0 548 186 3');continue
 if a[0]=='USB500':print('L USB500 711 53 0 513 34 3');continue
 if a[0] in ('BAT','VBUS','USB5','RC'):continue
 print('L',*a,*c[1:])
print('R BAT')
