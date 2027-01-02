from pathlib import Path
import shutil,sys,subprocess,csv,json
sys.path.insert(0,'../238-druid')
import profils
src=profils.src
refs={'C7','C8','C17','C18','C19','C22'}
def remplacer(path,r,sch):
 s=path.read_text()
 tag='(property "Reference" "'+r+'"'
 assert s.count(tag)==(2 if sch else 1)
 start=s.rindex(tag);end=s.index('(pin "' if sch else '(property "Datasheet"',start)
 data=s[start:end]
 for a,b in [('100n','1u')]+([('CL05B104KO5NNNC','CL05A105KA5NQNC'),('C1525','C52923')] if sch else []):
  assert data.count('"'+a+'"')==1,(r,a)
  data=data.replace('"'+a+'"','"'+b+'"')
 path.write_text(s[:start]+data+s[end:])
for name in ['V1','V2']:
 d=Path(name);d.mkdir(exist_ok=True)
 shutil.copytree(src,d,dirs_exist_ok=True)
 shutil.copyfile('V1.kicad_pcb',d/'Cyclope.kicad_pcb')
 report=Path('test-reports')/name;report.mkdir(exist_ok=True,parents=True)
 with open('../154-chgled/BOM.csv') as f:rows=list(csv.reader(f,delimiter=';'))
 if name=='V2':
  seen=set()
  for row in rows:
   r=row[1]
   if r in refs:
    assert row[2:5]==['100n','CL05B104KO5NNNC','C1525']
    remplacer(d/'Cyclope.kicad_pcb',r,False)
    remplacer(d/('F%02d.kicad_sch'%int(row[0])),r,True)
    row[2:5]=['1u','CL05A105KA5NQNC','C52923'];seen.add(r)
  assert seen==refs
 with open(report/'BOM.csv','w') as f:csv.writer(f,delimiter=';',lineterminator='\n').writerows(rows)
 subprocess.run(['kicad-cli','sch','erc','--format=json','--exit-code-violations','-o',str(report/'erc.json'),str(d/'Cyclope.kicad_sch')],check=True)
 profils.src=d
 profils.compare(name)
