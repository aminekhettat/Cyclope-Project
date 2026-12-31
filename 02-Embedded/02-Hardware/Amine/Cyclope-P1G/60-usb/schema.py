"""Vue pédagogique des deux trajets calculés par KiCad, toutes couches superposées."""
import pcbnew as k
art=['<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="688" viewBox="0 0 1040 688"><rect width="100%" height="100%" fill="#f3f6f9"/>']
def label(x,y,t,col='#1b364c',size=18):
 art.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" fill="{col}" font-size="{size}">{t}</text>')
label(28,37,'USB   /   Superposition des couches de la carte principale',size=23)
colors=['#007672','#b74419']
label(28,66,'D+   •   D1 et R19',colors[0]);label(250,66,'D−   •   D2 et R20',colors[1])
label(552,66,'Les cercles indiquent les traversées',size=16)
for j,src in enumerate(['../59-paire/KiCad/Paire','KiCad/Couloir']):
 b=k.LoadBoard(src+'/Principal.kicad_pcb')
 y0=87+j*299
 art.append(f'<rect x="20" y="{y0}" width="1000" height="280" rx="12" fill="white"/>')
 label(40,y0+30,['59    Deux traversées USB et un écart maximal de 8,55 mm','60    Cinq traversées USB et un écart maximal de 4,76 mm'][j])
 def xy(v):
  x,y=k.ToMM(v);return round(70+(x-84)*28,2),round(y0+51+(y-70)*19,2)
 for typ in (False,True):
  for t in b.GetTracks():
   n=t.GetNetname().split('/')[-1]
   if n not in ('USB_DM','USB_DP','DP','DM') or isinstance(t,k.PCB_VIA)!=typ:continue
   col=colors[int(n.endswith('M'))]
   x,y=xy(t.GetStart());u,v=xy(t.GetEnd())
   if typ:art.append(f'<circle cx="{x}" cy="{y}" r="5" stroke="{col}" stroke-width="2.5" fill="white"/>')
   else:art.append(f'<path d="M{x} {y}L{u} {v}" stroke="{col}" stroke-width="3" stroke-linecap="round"/>')
 for i in [19,20]:
  f=b.FindFootprintByReference('R'+str(i));x,y=xy(f.GetPosition())
  art.append(f'<rect x="{x-14}" y="{y-5}" width="28" height="10" rx="2" fill="#294461"/>')
 label(43,y0+219,'ESP32-S3',size=15);label(883,y0+183,'USB-C',size=15)
 if j:label(442,y0+103,'In5.Cu',size=15)
label(40,680,'Axes dilatés en hauteur pour la lecture. Les pastilles du connecteur et du module sont omises.',size=15)
open('trajets.svg','w').write('\n'.join(art+['</svg>']))
