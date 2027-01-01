"""Rejeu des générateurs H174 avec les matrices H217."""
import sys
from pathlib import Path
sys.path.insert(0,'../217-epaisseur')
import os
origine=Path.cwd()
os.chdir("../217-epaisseur")
import modele
os.chdir(origine)
for file in ['spice.py','impulsions.py']:
 p=Path('../174-horloge')/file
 exec(compile(p.read_text(),str(p),'exec'),{})
