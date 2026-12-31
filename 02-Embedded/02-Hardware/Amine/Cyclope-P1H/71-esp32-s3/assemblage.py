"""Contrôle du format de flash uniquement. Aucun port série ni téléversement."""
import csv,sys,subprocess,re,hashlib
from pathlib import Path
out,q=map(Path,sys.argv[1:3])
tools=q/'hardware/esp32/4.0.0/tools'
esptool=q/'tools/esptool_py/5.3.1/esptool'
rows=[]
for size,name in [(8,'complet8'),(8,'diagnostic8'),(16,'diagnostic16')]:
 src=out/('b'+str(size))
 app=src/'esp32_s3_ai_camera_vv.ino'
 boot=Path(str(app)+'.bootloader.bin')
 image=Path(str(app)+'.bin')
 dep=(src/'sketch/esp32_s3_ai_camera_vv.ino.cpp.d').read_text()
 hdr=Path(re.search(r'(\S+/qio_opi/include/sdkconfig.h)',dep)[1])
 settings=hdr.read_text()
 assert 'qio_opi/libbootloader_support.a' in Path(str(app)+'.map').read_text()
 assert all('#define CONFIG_'+s+' 1\n' in settings for s in ['SPIRAM_MODE_OCT','ESP_COREDUMP_ENABLE_TO_FLASH','BOOTLOADER_APP_ROLLBACK_ENABLE','ESPTOOLPY_FLASHSIZE_16MB'])
 assert all(1<<(p.read_bytes()[3]>>4)==size for p in (image,boot))
 table=out/(name+'.bin')
 subprocess.run([sys.executable,tools/'gen_esp32part.py','--flash-size',f'{size}MB',name+'.csv',table],check=True)
 merged=out/(name+'.test.bin')
 files=[(0,boot),(0x8000,table),(0xe000,tools/'partitions/boot_app0.bin'),(0x10000,image)]
 subprocess.run([esptool,'--chip','esp32s3','merge-bin','-o',merged,'--pad-to-size',f'{size}MB','--flash-mode','keep','--flash-freq','keep','--flash-size','keep',*[s for addr,f in files for s in (hex(addr),f)]],check=True,capture_output=True)
 buf=merged.read_bytes()
 assert len(buf)==size*2**20
 for addr,p in files:assert buf[addr:addr+p.stat().st_size]==p.read_bytes()
 with open(name+'.csv') as f:
  layout={x[0]:(int(x[3],0),int(x[4],0)) for x in csv.reader(f) if not x[0].startswith('#')}
 assert layout['ota_0'][0]==0x10000 and layout['ota_0'][1]==layout['ota_1'][1]
 margin=layout['ota_0'][1]-image.stat().st_size
 assert margin>0
 for part in ('ota_1','journal','critical','coredump'):
  addr,length=layout[part]
  assert buf[addr:addr+length]==b'\xff'*length
 rows.append([name,size,layout['ota_0'][1],margin,layout['coredump'][1],layout.get('spiffs',(0,0))[1],len(buf)-max(x+y for x,y in layout.values()),hashlib.sha256(table.read_bytes()).hexdigest()])
with open('assemblage.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Cas En_tête_Mio Taille_OTA Marge_image Coredump SPIFFS Libre_fin SHA256_table'.split());w.writerows(rows)
