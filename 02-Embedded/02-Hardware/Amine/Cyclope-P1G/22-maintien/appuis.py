import pcbnew as k,csv
b=k.LoadBoard('../21-humidite/KiCad/Flanc100/Protege.kicad_pcb')
with open('appuis.csv','w') as stream:
 w=csv.writer(stream,delimiter=';');w.writerow(['ref','mm_bord','mm_restant'])
 for f in b.GetFootprints():
  r=f.GetReference()
  if r=='J1':continue
  bbox=f.GetCourtyard(0).BBox()
  y=bbox.GetY()/1e6
  m=min(y-80,100-y-bbox.GetHeight()/1e6)
  assert m>.6+.2,(r,m)
  w.writerow([r,round(m,3),round(m-.6,3)])
