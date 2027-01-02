from base import *
shutil.copytree('essai1/Correction',dest,dirs_exist_ok=True)
b=k.LoadBoard(str(dest/'Cyclope.kicad_pcb'))
b.FindFootprintByReference('C112').Move(pt(0,-.008))
b.FindFootprintByReference('R112').Move(pt(.003,0))
b.BuildConnectivity();save(b)
