"""Concordance des codes et empreintes de la nomenclature avec les instances KiCad."""
from pathlib import Path
import csv,re
from collections import Counter
with open('BOM.csv') as f:header,*rows=csv.reader(f,delimiter=';')
src=Path("../333-angle/Correction")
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
formats=Counter()
for r in rows:
 m=re.search(r'_(\d{4})_\d{4}Metric',r[5])
 if r[1][0] in ('R','C') and r[1][1:].isdigit():assert m,r
 if m:
  assert m[1] in ('0402','0603','0805','1206'),r
  formats[m[1]]+=1
print('Formats impériaux, non montés inclus',formats)
cms=[r for r in rows if r[6]=='CMS']
assert len(cms)==135 and all(r[4] for r in cms)
print('Codes montés',len(set(r[4] for r in cms)))
