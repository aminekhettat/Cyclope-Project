from pathlib import Path
import re,csv,shutil,hashlib
from collections import Counter
src=Path('../227-sda/Liaisons')
dest=Path('Contours')
pcb='Cyclope.kicad_pcb'
pilot=(dest/pcb).read_text()
assert hashlib.sha256(pilot.encode()).hexdigest()=='9d5ce9fc85430af0dd02ec628e0d23b80118fda19f3ffef21f69bbbaba4a88e9'
for f in src.iterdir():
 if f.name==pcb:continue
 if f.is_dir():shutil.copytree(f,dest/f.name,dirs_exist_ok=True)
 else:shutil.copyfile(f,dest/f.name)
with open('Modifications.csv') as f:rows=list(csv.DictReader(f,delimiter=';'))
refs={r['Ref'] for r in rows if r['Modifie']=='1'}-{r['Ref'] for r in rows if r['Modifie']=='0'}
names={}
for lib,fp in [('Resistor_SMD','R_0402_1005Metric'),('Capacitor_SMD','C_0402_1005Metric'),('TestPoint','TestPoint_Pad_D1.0mm')]:
 mod=Path('/usr/share/kicad/footprints')/(lib+'.pretty')/(fp+'.kicad_mod')
 raw=mod.read_text()
 new=fp+'_H244'
 text=raw.replace('(footprint "'+fp+'"','(footprint "'+new+'"')
 for s in ('','-'):
  if lib=='Resistor_SMD':text=text.replace(s+'0.153641 ',s+'0.08 ')
  if lib=='Capacitor_SMD':
   for y in ('','-'):text=text.replace(s+'0.107836 '+y+'0.36)',s+'0.06 '+y+'0.39)')
  if lib=='TestPoint':text=text.replace('(end 0 0.7)','(end 0 0.72)')
 def mask(t):return re.sub(r'(?ms)^\t\(fp_(?:line|circle)\n(?:(?!^\t\)$).)*?\(layer "F.SilkS"\).*?^\t\)$','',t)
 assert mask(text.replace(new,fp))==mask(raw) and text.replace(new,fp)!=raw
 (dest/'Cyclope.pretty'/(new+'.kicad_mod')).write_text(text)
 names[lib+':'+fp]='Cyclope:'+new
pat=r'(?ms)^\t\(footprint "([^"]+)"\n.*?^\t\)$'
def blocks(s):return {re.search(r'\(property "Reference" "([^"]+)"',m[0])[1]:m[0] for m in re.finditer(pat,s)}
chosen=blocks(pilot)
seen={}
def repl(m):
 r=re.search(r'\(property "Reference" "([^"]+)"',m[0])[1]
 if r not in refs:return m[0]
 old=m[1];new=names[old]
 seen[r]=(old,new)
 return chosen[r].replace('"'+old+'"','"'+new+'"',1)
final=re.sub(pat,repl,(src/pcb).read_text())
assert seen.keys()==refs
(dest/pcb).write_text(final)
done=[]
for file in sorted(src.glob('*.kicad_sch')):
 text=file.read_text()
 def sym(m):
  ref=m[1]
  if ref not in seen:return m[0]
  old,new=seen[ref]
  assert m[2]==old,(m[2],ref)
  done.append(ref)
  return m[0].replace('"'+old+'"','"'+new+'"')
 updated=re.sub(r'\(property "Reference" "([^"]+)"(?:(?!\(property "Reference").)*?\(property "Footprint" "([^"]*)"',sym,text,flags=re.S)
 check=updated
 for old,new in names.items():check=check.replace('"'+new+'"','"'+old+'"')
 assert check==text
 (dest/file.name).write_text(updated)
print('Bibliothèque',Counter(v[1] for v in seen.values()),len(done))
assert sorted(done)==sorted(refs)
with open('Affectations.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['Ref','Avant','Apres'])
 for r in sorted(refs):w.writerow([r,*seen[r]])
