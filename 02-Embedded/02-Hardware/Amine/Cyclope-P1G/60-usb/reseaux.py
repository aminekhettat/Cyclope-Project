"""Contrôler le coût des traversées et les longueurs de cuivre hors fûts."""
import pcbnew as k,csv
with open('reseaux.csv','w') as f,open('trous.csv','w') as g:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('lot net mm vias'.split())
 a=csv.writer(g,delimiter=';',lineterminator='\n');a.writerow('lot net X Y diametre plages'.split())
 for lot,src in [(59,'../59-paire/KiCad/Paire'),(60,'KiCad/Couloir')]:
  b=k.LoadBoard(src+'/Principal.kicad_pcb')
  ts=list(b.GetTracks());vs=[t for t in ts if isinstance(t,k.PCB_VIA)]
  print(lot,len(vs))
  for n in ('IO_RESET_N','BAT_SDA','PWDN','RUN_EN','STOP','USB_DM','USB_DP'):
   tracks=[t for t in ts if t.GetNetname().split('/')[-1]==n]
   w.writerow([lot,n,round(sum(t.GetLength()/1e6 for t in tracks if t not in vs),6),sum(t in vs for t in tracks)])
   for t in tracks:
    if t not in vs:continue
    pads=[p for p in b.GetPads() if p.HitTest(t.GetPosition())]
    a.writerow([lot,n,*k.ToMM(t.GetPosition()),t.GetDrillValue()/1e6,' '.join(p.GetParentFootprint().GetReference()+'.'+p.GetNumber() for p in pads)])
