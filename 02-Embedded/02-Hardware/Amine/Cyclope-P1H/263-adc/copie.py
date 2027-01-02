"""Changer quatre valeurs et références sur copie après les calculs des ponts."""
import csv,shutil,sys,re,json,collections
from pathlib import Path
src=Path('../227-sda/Liaisons')
dest=Path('Mesure')
def make():
 assert Path('Verification.csv').exists()
 with open('../154-chgled/BOM.csv') as f:header,*rows=csv.reader(f,delimiter=';')
 by={r[1]:r for r in rows}
 refs={'R35':'R17','R36':'R17','R37':'R16','R26':'R16'}
 assert by['R17'][4]=='C852732' and by['R16'][4]=='C190095'
 shutil.copytree(src,dest,dirs_exist_ok=True)
 for file,count in [('BS.kicad_sym',1),('F05.kicad_sch',2),('Cyclope.kicad_pcb',1)]:
  path=dest/file
  text=path.read_text()
  for name,other in refs.items():
   old,new=by[name],by[other]
   assert old[5:]==new[5:]
   start=f'(property "Reference" "{name}"'
   assert text.count(start)==count
   for m in reversed(list(re.finditer(re.escape(start),text))):
    i=m.start()
    j=text.index('(property "Value"',i)
    assert j-i<600
    a='(property "Value" "10k"'
    assert text.startswith(a,j)
    text=text[:j]+a.replace('10k',new[2])+text[j+len(a):]
    if file=='F05.kicad_sch' and '(property "Footprint"' in text[j:j+130]:
     for key,col in [('MPN',3),('LCSC',4)]:
      a=f'(property "{key}" "{old[col]}"'
      pos=text.index(a,j)
      assert pos-j<650
      text=text[:pos]+a.replace(old[col],new[col])+text[pos+len(a):]
  if file=='F05.kicad_sch':
   for ref,other in refs.items():
    i=text.rindex(f'(property "Reference" "{ref}"')
    assert all(v in text[i:i+580] for v in by[other][2:5])
  path.write_text(text)
 for ref,other in refs.items():by[ref][2:5]=by[other][2:5]
 with open('BOM.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(header);w.writerows(rows)
 print(len(rows),len({r[4] for r in rows if r[4]}),sum(bool(r[4]) for r in rows))
make()
