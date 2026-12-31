"""Distances minimales géométriques entre centres des deux paires de pastilles."""
import pcbnew as k,math,csv
with open('decouplage.csv','w',newline='') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['lot','CI','capacité','rail_mm','masse_mm'])
 for id,src in [(39,'../39-commandes/KiCad/Synchro'),(40,'KiCad/Serie')]:
  b=k.LoadBoard(src+'/Principal.kicad_pcb')
  def point(ref,pin):return k.ToMM(b.FindFootprintByReference(ref).FindPadByNumber(str(pin)).GetPosition())
  for r,i,c in [('U202',1,'C203'),('U203',1,'C205'),('U203',5,'C206')]:
   w.writerow([id,r,c,*[round(math.dist(point(r,p),point(c,q)),3) for p,q in [(i,1),(2,2)]]])
