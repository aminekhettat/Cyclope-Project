"""Construire un essai du flux HTTPS dans un dossier temporaire. Aucun flash."""
import csv,re,subprocess,tempfile
from pathlib import Path
rev="756007d9e6e87e9ba475547e8f61445663f08558"
nom="esp32_s3_ai_camera_vv"
base="02-Embedded/01-Software/ESP32Cam_Cyclope_III/"+nom+"/"
def prendre(f):
 return subprocess.check_output(['git','show',rev+':'+base+f])
s=prendre(nom+'.ino').decode()
gpio={x['signal']:x['GPIO'] for x in csv.DictReader(open('interfaces.csv'),delimiter=';') if x['variante']=='Reserve'}
assert len(gpio)==len(set(gpio.values()))==16
for k,v in gpio.items():
 s,n=re.subn(r'^#define\s+'+k+r'_GPIO_NUM\s+-?\d+',f'#define {k}_GPIO_NUM {v}',s,flags=re.M)
 assert n==1
def zone(a,b,texte):
 global s
 i=s.index(a);j=s.index(b,i)
 s=s[:i]+texte+'\n  '+s[j:]
zone('size_t rgbSize','uint8_t *rgb','size_t rgbSize = cadre::total;')
zone('//alloc img recadree','//config encodeur','''if (!cadre::ranger(rgb,rgbSize,info.width,info.height)){
    jpeg_free_align(rgb);
    return false;
  }
  size_t cropSize=cadre::bloc;
  uint8_t *crop=rgb+cropSize;''')
zone('jpeg_free_align(crop);','int outputSize','''jpeg_free_align(rgb);
    return false;
  }
  size_t maxJpegSize=cadre::bloc;
  uint8_t *jpeg=rgb;''')
zone('jpeg_free_align(crop);','*jpegOut = jpeg;', '''if(ret!=JPEG_ERR_OK || outputSize<=0 || size_t(outputSize)>maxJpegSize){
    jpeg_free_align(rgb);
    return false;
  }
  ''')
i=s.rindex('esp_err_t handleHttpsStream(')
a,b=s[:i],s[i:]
for x,y in [('camera_fb_t *fb =','const uint32_t debut=millis();\n    camera_fb_t *fb ='),('free(jpegOut);','jpeg_free_align(jpegOut);'),('delay(200); //5fps','delay(cadre::pause(debut,millis(),200));')]:
 assert b.count(x)==1
 b=b.replace(x,y)
s='#include "cadre.h"\n'+a+b
# Conserver le graphe complet pour l’éditeur de liens, entrée inhibée au démarrage.
s='volatile bool banc69=false;\n'+s
for fonction in ('setup','loop'):
 x='void '+fonction+'() {'
 assert s.count(x)==1
 s=s.replace(x,x+'\n  if(!banc69){delay(1000);return;}')
assert 'jpeg_free_align(crop)' not in s
with tempfile.TemporaryDirectory() as td:
 p=Path(td)/nom;p.mkdir()
 (p/(nom+'.ino')).write_text(s)
 (p/'cadre.h').write_bytes(Path('cadre.h').read_bytes())
 for h in ('firmware_version.h','certificates.h'):(p/h).write_bytes(prendre(h))
 assert '4.0.0' in subprocess.check_output(['arduino-cli','core','list'],text=True)
 r=subprocess.run(['arduino-cli','compile','--fqbn','esp32:esp32:esp32s3:PSRAM=opi,FlashSize=16M','--jobs','2','--warnings','all','--build-path',td+'/cache','--build-property','compiler.cpp.extra_flags=-include "'+str(p/'firmware_version.h')+'"',str(p)],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
 for l in r.stdout.splitlines():
  if 'warning:' in l or 'error:' in l or '%' in l:print(l.replace(td,'banc').split('/')[-1])
 r.check_returncode()
