"""Plan de lecture orthographique des deux faces. Unité interne du SVG en mm carte."""
import pcbnew as k,csv
from pathlib import Path
b=k.LoadBoard('KiCad/Cyclope.kicad_pcb')
def xy(p):return p.x/1e6-70,70-p.y/1e6
def dot(x,y,r,c):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1440" viewBox="0 0 60 54" font-family="DejaVu Sans,sans-serif"><rect width="60" height="54" fill="#f3f5f8"/>']
for h,layer in enumerate([k.F_Cu,k.B_Cu]):
 dz=10+25*h
 def x(a):return 62.25-a if h else a-2.25
 def point(a,c):return str(x(a))+','+str(dz-c)
 def label(a,c,t,size,color):s.append(f'<text x="{a}" y="{c}" font-size="{size}" fill="{color}">{t}</text>')
 label(4.25,dz-7.9,'CYCLOPE     /     H121      •      '+('B.Cu    côté verrou et batterie    /    vue retournée' if h else 'F.Cu    côté WROOM    /    premier routage'),.82,'#183853')
 s.append('<polygon fill="#123d46" points="'+' '.join(point(*p) for p in [(6.5,7),(58,7),(58,-12.55),(37,-12.55),(37,-13.45),(6.5,-13.45)])+'"/>')
 for t in b.GetTracks():
  if isinstance(t,k.PCB_VIA) or t.GetLayer()!=layer:continue
  color='#ffac5c' if t.GetNetname() in ['BAT','VBUS','VSYS','LX1','LX2','USB5'] else '#72d2be'
  s.append(f'<polyline points="{point(*xy(t.GetStart()))} {point(*xy(t.GetEnd()))}" stroke="{color}" stroke-linecap="round" stroke-width="{t.GetWidth()/1e6}"/>')
 for t in b.GetTracks():
  if isinstance(t,k.PCB_VIA):
   a,c=xy(t.GetPosition());s.extend([dot(x(a),dz-c,.2,'#d7c999'),dot(x(a),dz-c,.1,'#193445')])
 for row in csv.reader(open('Implantation.csv'),delimiter=';'):
  if row[1]!=str(h):continue
  r=row[0];l,u,v,w=map(float,row[5:])
  if r=='U4':l,u,v,w=19,37,-12.25,6.75
  a=min(x(l),x(u));width=u-l;height=w-v
  s.append(f'<rect x="{a}" y="{dz-w}" width="{width}" height="{height}" rx=".09" stroke="#90b1c2" stroke-width=".035" fill="#0b2539" fill-opacity=".67"/>')
  size=min(.77,max(width,height)*1.44/len(r),min(width,height)*.58)
  s.append(f'<g transform="translate({a+width/2} {dz-(v+w)/2}) rotate({-90 if height>width else 0})" text-anchor="middle">')
  label(0,size*.35,r,size,'#ffe294' if r.startswith(('J','U','SW')) else 'white');s.append('</g>')
label(4.25,51,'Traits orange   BAT, VBUS, USB5, VSYS et LX     •     Vert   autres pistes     •     Cercles   vias',.71,'#183853')
label(4.25,52.4,'' + str(sum(1 for _ in open('Ouverts.csv'))-1) + ' connexions ouvertes     /     Repères centrés sur les empreintes     /     Hors fabrication',.72,'#933712')
Path('Carte.svg').write_text('\n'.join(s+['</svg>'])+'\n')
