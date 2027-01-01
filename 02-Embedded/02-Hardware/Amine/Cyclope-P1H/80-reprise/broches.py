import pcbnew as k,csv
b=k.LoadBoard('../../Cyclope-P1E/Dossier/P1A.kicad_pcb')
with open('usb.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Repère Valeur Broche Net'.split())
 for p in sorted(b.GetFootprints(),key=lambda x:x.GetReference()):
  for a in p.Pads():
   if a.GetNetname() in ['USB5','VBUS','OV','UV'] or p.GetReference() in ('D1','D2','D3','D4','D5'):
    w.writerow([p.GetReference(),p.GetValue(),a.GetNumber(),a.GetNetname()])
