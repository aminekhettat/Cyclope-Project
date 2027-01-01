"""Changer quatre valeurs et références sur copie après les calculs des ponts."""
import csv,shutil,sys,re,json,collections
from pathlib import Path
src=Path('../164-diodes/Renfort')
dest=Path('Mesure')
def make():
 assert Path('Seuils.csv').exists()
 with open('../154-chgled/BOM.csv') as f:header,*rows=csv.reader(f,delimiter=';')
 by={r[1]:r for r in rows}
 refs={'R35':'R4','R36':'R4','R37':'R16','R26':'R16'}
 assert by['R4'][4]=='C852664' and by['R16'][4]=='C190095'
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
def verifier():
 def drc(path):
  d=json.loads(path.read_text())
  assert not d['unconnected_items'] and not d['schematic_parity'] and not d.get('footprint_errors')
  return collections.Counter((v['type'],*sorted(i['uuid'] for i in v['items'])) for v in d['violations'])
 assert drc(Path('reference.json'))==drc(src.parent/'reference.json')
 assert not any(drc(Path(n+'.json')) for n in ('030','110','1016','experimental'))
 assert not any(s['violations'] for s in json.loads(Path('erc.json').read_text())['sheets'])
 def neutralise(p):return re.sub(r'\(property "Value" "(?:24k9|10k) 0.1%"',r'(property "Value" "10k"',p.read_text())
 assert neutralise(dest/'Cyclope.kicad_pcb')==neutralise(src/'Cyclope.kicad_pcb')
if sys.argv[1]=='carte':make()
elif sys.argv[1]=='verifier':verifier()
else:
 sys.path.insert(0,'../163-usb')
 import essai
 essai.dest=dest
 essai.check(sys.argv[1])
