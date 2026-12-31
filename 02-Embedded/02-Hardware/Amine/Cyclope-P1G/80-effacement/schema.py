"""Modifier le schéma contrôlé du lot 79 sans toucher à la configuration de référence."""
from pathlib import Path
import shutil,re,uuid
src=Path('../79-local')
dest=Path('KiCad')
shutil.copytree(src/dest,dest,dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
def update(line):
 if 'U2_F7' in line or line.startswith('U2;'):
  return line.replace('74HC74PW-Q100,118','SN74HCS74PWR').replace('74HC74PW-Q100','SN74HCS74').replace('C547155','C2866652').replace(';CLEAR AON',';SAFE AON')
 if 'R13_F7' in line or line.startswith('R13;'):
  return line.replace('10k','3k3').replace('C25744','C25890').replace('0402WGF1002TCE','0402WGF3301TCE').replace(';AON SAFE',';NTIME SAFE')
 return line.replace(';DS CLEAR',';DS VALID').replace('P1G-79','P1G-80')
for file in ['Protege.kicad_sch','F7.kicad_sym']:
 p=dest/file;lines=p.read_text().splitlines(True)
 for ref,n in [('U3',11),('C10',5)]:
  if file.endswith('_sch'):
   k=next(i for i,l in enumerate(lines) if l.startswith('(symbol(lib_id "F7:'+ref+'_F7"'))
   assert lines[k-n+1].startswith('(wire')
   del lines[k-n+1:k+1]
  lines=[l for l in lines if not re.match(r'^\(symbol "(F7:)?'+ref+'_F7"',l)]
 s=''.join(update(l) for l in lines)
 if file.endswith('_sch'):
  for coord,old,new in [('223.52 55.88','CLEAR','SAFE'),('137.16 193.04','CLEAR','VALID'),('215.9 218.44','AON','NTIME')]:
   a='(label "'+old+'"(at '+coord;assert s.count(a)==1
   s=s.replace(a,a.replace(old,new))
  texts=''
  for i,t in enumerate(['U4 et U8 tirent SAFE à la masse.','SAFE efface directement ARM sur U2.1.','R13 relie NTIME à SAFE.','VALID ne pilote que le retour par R4.']):
   texts+=f'(text "{t}" (exclude_from_sim no)(at 302 {52+6*i} 0)(effects(font(size 1.4 1.4))(justify left bottom))(uuid "{uuid.uuid5(uuid.NAMESPACE_URL,t)}"))\n'
  s=s.replace('(text "SAFE bas',texts+'(text "SAFE bas')
 p.write_text(s)
Path('nomenclature.csv').write_text(''.join(update(l) for l in (src/'nomenclature.csv').read_text().splitlines(True) if not l.startswith(('C10;','U3;'))))
