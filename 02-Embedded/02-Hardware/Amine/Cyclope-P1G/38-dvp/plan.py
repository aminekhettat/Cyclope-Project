"""Plan de lecture des 16 segments logiques du bus, en coordonnées du PCB."""
from pathlib import Path
import pcbnew as k
b=k.LoadBoard('KiCad/Bus/Principal.kicad_pcb')
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1460" height="955" viewBox="0 0 1460 955" font-family="DejaVu Sans,sans-serif"><rect width="1460" height="955" fill="#f3f6fa"/>']
def label(x,y,t,z=17,c='#173553',w=400):
 s.append(f'<text x="{x}" y="{y}" font-size="{z}" fill="{c}" font-weight="{w}">{t}</text>')
label(45,52,'Cyclope GEN3   /   Bus image 8 bits',32,w=700)
label(45,87,'Même vue depuis la face avant pour les deux panneaux. Les pastilles arrière sont vues par transparence.')
colors=['#215ac4','#bf3e22','#12745a','#8653b4','#0a778b','#9c3458','#8e5c00','#354357']
for j in range(2):
 x0=42+710*j
 s.append(f'<rect x="{x0}" y="119" width="664" height="730" rx="12" fill="white" stroke="#bfd0df"/>')
 label(x0+22,158,['J2 vers U301    /    côté caméra','U301 vers U4    /    côté ESP32-S3'][j],22,w=700)
 nets=[('Y'+str(i+2) if j==0 else 'D'+str(i)) for i in range(8)]
 for i,n in enumerate(nets):label(x0+32+78*i,200,n,18,colors[i],700)
 def p(v):
  x,y=k.ToMM(v);return x0+330+(x-[85.7,89.1][j])*54,509+(y-72)*54
 for ref in (['J2','U301'] if j==0 else ['U301','U4']):
  for pad in b.FindFootprintByReference(ref).Pads():
   n=pad.GetNetname()
   if n not in nets:continue
   r=pad.GetBoundingBox();a,d=p(r.GetOrigin());u,v=p(r.GetEnd())
   s.append(f'<rect x="{a}" y="{d}" width="{u-a}" height="{v-d}" fill="{colors[nets.index(n)]}" opacity=".21"/>')
   label((x0+130 if ref==['J2','U4'][j] else x0+515),(v+d)/2+5,pad.GetNumber(),13)
 for via in [False,True]:
  for t in b.GetTracks():
   n=t.GetNetname()
   if n not in nets or via!=isinstance(t,k.PCB_VIA):continue
   c=colors[nets.index(n)];x,y=p(t.GetStart());u,v=p(t.GetEnd())
   if via:s.append(f'<circle cx="{x}" cy="{y}" r="6" fill="white" stroke="{c}" stroke-width="3"/>')
   else:
    pattern={k.F_Cu:'none',k.B_Cu:'9 3',k.In2_Cu:'2 4',k.In5_Cu:'10 4 2 4'}[t.GetLayer()]
    s.append(f'<path d="M{x},{y} L{u},{v}" fill="none" stroke="{c}" stroke-dasharray="{pattern}" stroke-width="3.3" stroke-linecap="round"/>')
 label(x0+26,825,'Numéros des pastilles aux extrémités   •   1 mm = 54 px',15)
for i,(pat,n) in enumerate(zip(['none','9 3','2 4','10 4 2 4'],['F.Cu','B.Cu','In2.Cu','In5.Cu'])):
 x=54+i*201;s.append(f'<path d="M{x},886 h62" stroke="#173553" stroke-width="3" stroke-dasharray="{pat}"/>');label(x+76,892,n)
label(870,892,'Cercles blancs = vias traversants')
label(50,932,'Lot 38    /    Autres réseaux masqués    /    40 connexions ouvertes sur le reste de la carte    /    Étude uniquement',16,w=700)
Path('bus.svg').write_text('\n'.join(s+['</svg>']))
