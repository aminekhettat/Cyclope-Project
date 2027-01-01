"""Estimer les octets à transporter, aucun média écrit sur disque."""
from PIL import Image,ImageOps
import csv,subprocess,io
rev='756007d9e6e87e9ba475547e8f61445663f08558'
def git(*args):return subprocess.check_output(['git',*args])
src=git('show',rev+':02-Embedded/01-Software/ESP32Cam_Cyclope_III/esp32_s3_ai_camera_vv/esp32_s3_ai_camera_vv.ino').decode()
for token in ('FRAMESIZE_XGA','CROP_W = 640','CROP_H = 640','JPEG_PIXEL_FORMAT_RGB565_LE','JPEG_SUBSAMPLE_420','encConfig.quality = 60'):assert token in src
with open('images.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Cas Objet_git Largeur Hauteur Octets Débit_5ips_Mbps BLE_2_ms TCP_20_ms'.split())
 seen=set()
 for line in git('ls-tree','-rz',rev,'--',':(top)03-Vision').split(b'\0'):
  if not line.endswith(b'.jpg'):continue
  meta,path=line.split(b'\t',1);oid=meta.split()[-1].decode()
  name=path.decode().split('/')[-1]
  if oid in seen or not (name=='result_initial.jpg' or name.startswith(('les-personnes','photoavecschema','train_batch','val_batch'))):continue
  seen.add(oid)
  im=Image.open(io.BytesIO(git('cat-file','blob',oid))).convert('RGB')
  xga=ImageOps.fit(im,(1024,768),method=Image.Resampling.LANCZOS)
  tile=xga.crop((192,64,832,704))
  tile=tile.point([(i>>n)*255//(255>>n) for n in (3,2,3) for i in range(256)])
  buf=io.BytesIO();tile.save(buf,'JPEG',quality=60,subsampling=2,optimize=False)
  b=buf.tell()
  w.writerow([name.split('.')[0][:20],oid,*im.size,b,b/25000,b/250,b/2500])
