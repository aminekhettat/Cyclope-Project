"""Deux projections locales du même sous-ensemble en partant du générateur de H44."""
from pathlib import Path
import shutil,subprocess
src=Path('../44-temperature')
for direct in [True,False]:
 name='alimentation_axp' if direct else 'hybride'
 d=Path(name)
 (d/'KiCad').mkdir(exist_ok=True,parents=True)
 for f in ['fp-lib-table','Signal.kicad_pro']:shutil.copy(src/'KiCad'/f,d/'KiCad'/f)
 (d/'KiCad/Cyclope.pretty').mkdir(exist_ok=True)
 s=(src/'schema.py').read_text()
 s=s[:s.index('text(19,18')]+"""text(19,18,'CYCLOPE   /   GEN 3      •      H48      """+name.upper().replace('_',' ')+"""',2.8)
text(19,28,'J0 virtuel, points ADC amont à étudier. V33 vient de U3. FB retourne sur U3. Comparaison sans routage.',1.8)
component('J0','Interfaces','','','',55.88,55.88,'V33 GND FB AL1 AL2 """+('AL3 ' if direct else '')+"""EN_IO EN_A EN_D DOVDD AVDD DVDD','V33 GND FB ALDO1 ALDO2 """+('ALDO3 ' if direct else '')+"""EN_IO EN_A EN_D IO A D','ppipp"""+('p' if direct else '')+"""oooiii')
rc('R9','C46006','280k',55.88,134.62,'V33 FB')
rc('R10','C852808','49k9',55.88,160.02,'FB GND')
"""
 coords={'R9':(5,5),'R10':(5,7)}
 for j,(en,out) in enumerate([('EN_IO','DOVDD'),('EN_A','AVDD'),('EN_D','DVDD')]):
  y=55.88+j*55.88
  x=12+j*11
  num=151+j
  al='AL'+str(1+j)
  coords.update({'U'+str(num):(x,8),'R'+str(num):(x,12),'C'+str(151+2*j):(x-3.5,7),'C'+str(152+2*j):(x+3.5,7)})
  if j<2 or direct:
   ct='CT'+str(j+1)
   coords['C'+str(481+j)]=(x-3.5,9)
   s+=f"""place('U{num}','C2681320','Package_TO_SOT_SMD:SOT-23-6',152.4,{y},'{al} GND {en} {ct} {out} {out}','VIN GND ON CT QOD OUT','vvixxp')
rc('C{481+j}','C106259','470p',228.6,{y},'{ct} {al}')
"""
  else:
   al='V33'
   s+=f"""place('U153','C2867152','Package_TO_SOT_SMD:SOT-23-5',152.4,{y},'V33 GND EN_D NC DVDD','IN GND EN NC OUT','vvixp')
"""
  s+=f"""rc('R{num}','C25744','10k',330.2,{y+20.32},'{en} GND')
rc('C{151+2*j}','C52923','1u',279.4,{y},'{al} GND')
rc('C{152+2*j}','C52923','1u',330.2,{y},'{out} GND')
"""
 s+=(src/'schema.py').read_text()[(src/'schema.py').read_text().index('out=Path('):]
 p=(src/'placement.py').read_text()
 p=p[:p.index('coords=')]+'coords='+repr(coords)+'\n'+p[p.index('def read('):]
 for f,v in [('schema.py',s),('placement.py',p)]:
  v=v.replace('h44/',f'h48/{name}/').replace('Therm','Alim').replace('P1H-44','P1H-48').replace("['../19-monocarte','.']","['../../19-monocarte','..']").replace("'../../Cyclope-P1G/","'../../../Cyclope-P1G/")
  (d/f).write_text(v)
  with (d/'controle.txt').open('w' if f=='schema.py' else 'a') as log:subprocess.run(['python3',f],cwd=d,stdout=log,check=True)
d=Path('protegee')
shutil.copytree('hybride/KiCad',d/'KiCad',dirs_exist_ok=True)
for f in ('schema.py','placement.py'):
 v=(Path('hybride')/f).read_text().replace('hybride/','protegee/').replace('HYBRIDE','HYBRIDE PROTEGEE')
 if f=='schema.py':
  v=v.replace('C106259','C113780').replace('470p','1n')
  v=v.replace("'V33 GND EN_D NC DVDD'","'VIN_D GND EN_D NC DVDD'").replace("167.64000000000001,'V33 GND'","167.64000000000001,'VIN_D GND'")
  v=v.replace('out=Path(','''place('D481','C179457','Diode_SMD:D_SOD-523',228.6,167.64,'VIN_D V33')
text(19,235,'D481 entre V33 et le condensateur local C155. U153 régule ensuite le cœur à 1,5 V.',1.8)
out=Path(''')
  v=v.replace('out=Path(',Path('annotation.py').read_text()+'out=Path(')
  v+="\nassert {k for k,v in got.items() if v=='VIN_D'}=={('C155','1'),('D481','1'),('U153','1')}\n"
 else:v=v.replace('coords={',"coords={'D481':(30.5,9),")
 (d/f).write_text(v)
 with (d/'controle.txt').open('w' if f=='schema.py' else 'a') as log:subprocess.run(['python3',f],cwd=d,stdout=log,check=True)
