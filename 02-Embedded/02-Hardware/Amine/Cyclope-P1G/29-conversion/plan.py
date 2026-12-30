"""Vue de contrôle de la face avant, cuivre et traversées sur le PCB KiCad."""
import pcbnew as k
b=k.LoadBoard('KiCad/Principal.kicad_pcb')
def xy(v):return (v.x/1e6,v.y/1e6)
colors={'LX1':'#e78631','LX2':'#cf4f28','V33':'#d9b636','SYS':'#38ddc1','FB':'#e995dd','GND':'#8cb1c7','RUN_EN':'#a3d986'}
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="800" viewBox="107 72 15 12" font-family="sans-serif"><rect x="107" y="72" width="15" height="12" fill="#13263b"/>']
def col(t):return colors.get(t.GetNetname().split('/')[-1],'#677086')
for f in b.GetFootprints():
 for pad in f.Pads():
  if not pad.IsOnLayer(k.F_Cu) or not pad.GetNumber():continue
  bb=pad.GetBoundingBox();x,y=xy(bb.GetOrigin());w,h=xy(bb.GetSize())
  if not 107<x<121 or not 72<y<82:continue
  s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx=".06" fill="{col(pad)}" stroke="#122235" stroke-width=".017"><title>{f.GetReference()}.{pad.GetNumber()}</title></rect>')
for t in b.GetTracks():
 if isinstance(t,k.PCB_VIA):continue
 x,y=xy(t.GetStart());u,v=xy(t.GetEnd())
 s.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke-width="{t.GetWidth()/1e6}" stroke="{col(t)}" stroke-linecap="round"/>')
for t in b.GetTracks():
 if not isinstance(t,k.PCB_VIA):continue
 x,y=xy(t.GetPosition())
 s.append(f'<circle cx="{x}" cy="{y}" r=".15" stroke-width=".1" stroke="{col(t)}" fill="#13263b"/>')
for i,(net,color) in enumerate(colors.items()):
 s.append(f'<text x="{107.55+1.93*i}" y="83.21" font-size=".41" font-weight="bold" fill="{color}">{net}</text>')
s.append('<path d="M107.9 81.72 H121 V72" fill="none" stroke="#fff" stroke-width=".035"/></svg>')
open('conversion.svg','w').write(''.join(s))
