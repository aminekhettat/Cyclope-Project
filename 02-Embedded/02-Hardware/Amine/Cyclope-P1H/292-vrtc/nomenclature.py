"""Concordance des codes et empreintes de la nomenclature avec les instances KiCad."""
from pathlib import Path
import csv,re
from collections import Counter
with open('BOM.csv') as f:header,*rows=csv.reader(f,delimiter=';')
src=Path('Correction')
seen=set();diff=[]
for sheet in src.glob('F*.kicad_sch'):
 s=sheet.read_text()
 for m in re.finditer(r'\(symbol\(lib_id .*?\(instances\(project ',s,re.S):
  fields=dict(re.findall(r'\(property "([^"]+)" "([^"]*)"',m[0]))
  ref=fields['Reference']
  if ref=='#FLG01':continue
  assert ref not in seen;seen.add(ref)
  row=next(r for r in rows if r[1]==ref)
  for key,idx in [('Value',2),('MPN',3),('LCSC',4),('Footprint',5)]:
   if fields.get(key,'')!=row[idx]:diff.append([ref,key,fields.get(key,''),row[idx]])
print(len(seen),'instances',len(diff),'écarts',diff[:5])
assert seen=={r[1] for r in rows} and len(seen)==166 and not diff
print('Codes distincts',len(set(r[4] for r in rows if r[4])),'Pièces codées',sum(bool(r[4]) for r in rows))
