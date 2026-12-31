import pcbnew as k,csv
b=k.LoadBoard('KiCad/Touches.kicad_pcb')
with open('corps.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['ref','x','y','dx','dy','h'])
 for fp in sorted(b.GetFootprints(),key=lambda f:f.GetReference()):
  if not fp.IsFlipped():continue
  x,y=k.ToMM(fp.GetPosition());r=fp.GetReference()
  # Volume maximal de travail, broches comprises.
  dims={'C':(1.6,.7,.7),'R':(1.6,.7,.7),'U':(3.6,3,1.45),'J':(1.5,1.5,.65)}[r[0]]
  w.writerow([r,round(x-45,4),round(84-y,4),*dims])
