import pcbnew as k,csv
b=k.LoadBoard('KiCad/Tempe.kicad_pcb')
assert k.ToMM(b.GetDesignSettings().GetBoardThickness())==.8
with open('corps.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow('ref x y dx dy h'.split())
 for p in b.GetFootprints():
  r=p.GetReference()
  x,y=k.ToMM(p.GetPosition())
  dx,dy,h=(3.2,3.2,1.2) if r=='U1' else (1.7,.9,1) if r=='RT1' else (1.5,1.5,.7) if r.startswith('J') else (1.1,.6,.7)
  w.writerow([r,round(x-100,4),round(y-80,4),dx,dy,h])
