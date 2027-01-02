"""Matrices avec les condensateurs d’entrée et de sortie du convertisseur."""
from pathlib import Path
src=Path('../232-courant/extraction.py').read_text()
mark=' tests=ports.get(net,cases[net])'
assert src.count(mark)==1
src=src.replace(mark,mark+"""
 assert net in ('V33','GND')
 caps=['C8','C9','C10','C11','C12','C21','C22','C113']
 if net=='GND':caps+=['C5','C6','C7']
 tests=tests+[(u,'U3.6',u+'.1') if net=='V33' else (u,u+'.2','U3.8') for u in caps]
 if net=='V33':
  pads=[[f.GetReference(),a.GetNumber(),a.GetNetname(),a.GetPosition().x/1e6,a.GetPosition().y/1e6,a.GetLayerName()] for f in b.GetFootprints() if f.GetReference() in caps+['U3','U4','D481'] for a in f.Pads() if a.GetNetname() in ['V33','GND']]
  save('Contacts','Ref Pad Net X_mm Y_mm Couche',sorted(pads))
""")
exec(compile(src,'extraction.py','exec'))
