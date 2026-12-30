"""Étendre le banc du lot 06, sans toucher à la carte expérimentale du monobloc."""
from pathlib import Path
src=Path('../06-relachement/cuivre.py').read_text()
src=src.replace('nets.xml','Protege.xml').replace('nomenclature.csv','bom-Protege.csv').replace('KiCad/Verrou.','KiCad/Protege/Protege.')
src=src.replace('W,H=48,32','W,H=48,43').replace("xy={'J1':","xy={'U4':(8,35),'C11':(10,32),'R13':(4,31),'R14':(12,37),'U5':(22,35),'C12':(18,34),'C13':(26,34),'J1':")
exec(src)
