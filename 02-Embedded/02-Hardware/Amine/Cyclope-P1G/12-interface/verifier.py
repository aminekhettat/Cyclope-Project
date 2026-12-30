"""Comparer le MCU et le connecteur, puis compiler en mode diagnostic sans sortie binaire persistante."""
from pathlib import Path
import tempfile,subprocess,re,csv,sys,xml.etree.ElementTree as ET,shutil,json
def compiler(repertoire):
 dest=Path(repertoire).resolve()
 rev=subprocess.check_output(['git','-C',dest,'rev-parse','HEAD'],text=True).strip()
 assert rev=='756007d9e6e87e9ba475547e8f61445663f08558'
 s=dest/'02-Embedded/01-Software/ESP32Cam_Cyclope_III'
 config=json.loads((s/'toolchain.json').read_text())
 assert config['core_version']=='4.0.0' and config['fqbn']=='esp32:esp32:esp32s3:PSRAM=opi,FlashSize=16M'
 assert '4.0.0' in subprocess.check_output(['arduino-cli','core','list'],text=True)
 with tempfile.TemporaryDirectory() as td:
  p=Path(td)/'esp32_s3_ai_camera_vv'
  shutil.copytree(s/p.name,p,ignore=shutil.ignore_patterns('build','.git'))
  ino=p/(p.name+'.ino')
  code=ino.read_text()
  assert extraire(code)==original
  for sig in cible:
   code,n=re.subn(r'^#define\s+'+sig+r'_GPIO_NUM\s+-?\d+', '',code,flags=re.M)
   assert n==1
  assert code.count('void setup() {')==1 and code.count('void loop() {')==1
  code=code.replace('void setup() {','void setup() {\n  for (;;) delay(1000);').replace('void loop() {','void loop() {\n  return;')
  ino.write_text(profil+'\n'+code)
  r=subprocess.run(['arduino-cli','compile','--fqbn',config['fqbn'],'--jobs','2','--warnings','all','--build-path',td+'/cache','--build-property','compiler.cpp.extra_flags=-include "'+str(p/'firmware_version.h')+'"',str(p)],text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
  log=re.sub(r'(/[^ \n:]+)?/packages/esp32/','esp32/',r.stdout.replace(td,'banc'))
  Path('compilation.log').write_text(rev+'\n'+config['fqbn']+'\n'+log)
  r.check_returncode()
def extraire(s):
 return {a:int(b) for a,b in re.findall(r'^#define\s+(\w+)_GPIO_NUM\s+(-?\d+)',s,re.M)}
base=Path('../01-validation')
original=extraire((base/'Entrees/profil.h').read_text())
with tempfile.TemporaryDirectory() as tmp:
 path=Path(tmp)/'nets.xml'
 subprocess.run(['kicad-cli','sch','export','netlist','--format','kicadxml','-o',path,'../07-usb/KiCad/P1A.kicad_sch'],check=True)
 root=ET.parse(path)
nets={n.get('name'):{(x.get('ref'),x.get('pin')):x.get('pinfunction') for x in n.findall('node')} for n in root.findall('.//net')}
assert root.find('.//comp[@ref="U4"]/value').text=='ESP32-S3-WROOM-1-N16R8'
cible={}
broches={'PWDN':8,'RESET':6,'XCLK':13,'PCLK':17,'VSYNC':7,'HREF':9,'SIOD':3,'SIOC':5,**{'Y'+str(i+2):n for i,n in enumerate([19,21,22,20,18,16,14,12])}}
rows=[]
for x in csv.DictReader(open(base/'Mesures/GPIO.csv',encoding='utf-8-sig'),delimiter=';'):
 sig=x['logiciel'];net=x['reseau'];cote=net
 if sig in ('RESET','XCLK'):
  r,cote={'RESET':('R33','RESET'),'XCLK':('R32','MCLK')}[sig]
  assert (r,'1') in nets[net] and (r,'2') in nets[cote]
  assert root.find('.//comp[@ref="'+r+'"]/value').text=='0R'
 assert ('J2',str(broches[sig])) in nets[cote]
 [(pad,io)]=[(p,v) for (a,p),v in nets[net].items() if a=='U4']
 assert io==x['pin_HW']
 cible[sig]=int(io[2:])
 rows.append([sig,net,pad,cible[sig],broches[sig],original[sig]])
assert len(cible)==len(set(cible.values()))==16
assert set(original)==set(cible)
assert all(cible[sig]!=original[sig] for sig in cible)
with open('affectation.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['Signal','Réseau','Pastille_U4','GPIO','J2','Ancien_GPIO']);w.writerows(rows)
profil='// Étude uniquement. Profil électrique non qualifié.\n'+'\n'.join(f'#define {k}_GPIO_NUM {v}' for k,v in cible.items())+'\n'
assert extraire(profil)==cible
Path('profil.h.txt').write_text(profil)
count=0
for i,k in enumerate(cible):
 for j in list(cible)[i+1:]:
  test=cible.copy();test[k],test[j]=test[j],test[k]
  assert test!=extraire(profil)
  count+=1
print('GPIO',len(cible),'permutations refusées',count)
if len(sys.argv)>1:compiler(sys.argv[1])
