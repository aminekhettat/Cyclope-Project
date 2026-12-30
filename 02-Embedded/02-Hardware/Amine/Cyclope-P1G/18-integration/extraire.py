import pcbnew as k,csv
b=k.LoadBoard('KiCad/Protege.kicad_pcb')
with open('positions.csv','w') as stream:
 w=csv.writer(stream,delimiter=';');w.writerow(['ref','x','z','dx','dz','h'])
 for f in b.GetFootprints():
  r=f.GetReference()
  x,z=k.ToMM(f.GetPosition().x)-100,k.ToMM(f.GetPosition().y)-80
  d=f.GetCourtyard(0).BBox()
  dx,dz=d.GetWidth()/1e6,d.GetHeight()/1e6
  if r=='J1':dx,dz=1.6,6.32
  h=1.4 if r.startswith('U') else 1.45 if r.startswith('C') and dx>2.5 else 1.1 if r.startswith('D') else .65
  w.writerow([r,round(55+x,3),round(z-11.4,3),round(dx,3),round(dz,3),h])
