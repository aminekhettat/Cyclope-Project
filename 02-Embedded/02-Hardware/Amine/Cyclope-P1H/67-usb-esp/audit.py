"""Lecture seule de la branche ESP, du core Arduino et du descripteur de référence."""
from pathlib import Path
import subprocess,csv,hashlib,sys,json,re
p=Path(sys.argv[1])
desc=Path(sys.argv[2]).read_bytes()
sha=hashlib.sha256(desc).hexdigest()
assert sha=='8a7d68d7bce2ebdbd47c50330b45872b55e1db74b429cdeca9dd8ad9fac124a5'
s=desc.decode()
assert all(re.search(q,s) for q in (r'ID 303a:1001',r'bmAttributes +0xc0',r'MaxPower +500mA'))
ref='756007d9e6e87e9ba475547e8f61445663f08558'
loc=ref+':02-Embedded/01-Software/ESP32Cam_Cyclope_III/'
def file(f):return subprocess.check_output(['git','show',loc+f],text=True)
v=json.loads(file('toolchain.json'))
ino=file('esp32_s3_ai_camera_vv/esp32_s3_ai_camera_vv.ino')
assert v['core_version']=='4.0.0' and 'USBMode=' not in v['fqbn']
assert 'Serial.begin(115200)' in ino and not re.search(r'tud_|tinyusb|USB\.begin',ino,re.I)
base=p/'hardware/esp32/4.0.0'
opts=(base/'boards.txt').read_text().splitlines()
for name,first in [('USBMode','hwcdc'),('CDCOnBoot','default')]:
 assert next(l for l in opts if l.startswith('esp32s3.menu.'+name+'.')).split('.')[3].split('=')[0]==first
core=(base/'cores/esp32/USB.cpp').read_text()
assert all(x in core for x in ('tud_mount_cb','tud_suspend_cb','tud_resume_cb','tud_umount_cb','usb_power_ma(500)'))
header=(p/'tools/esp32s3-libs/4.0.0/include/soc/esp32s3/register/soc/usb_serial_jtag_reg.h').read_text()
assert 'USB_BUS_RESET_INT_RAW' in header and 'SOF_INT_RAW' in header
with open('audit.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['Référence','Résultat observé'])
 w.writerows([['Branche ESP32CAMSW',ref],['FQBN',v['fqbn']],['Core',v['core_version']],['Premier choix USBMode','hwcdc'],['Premier choix CDCOnBoot','Disabled'],['TinyUSB dans le .ino','Aucune initialisation trouvée'],['Registres Serial/JTAG','SOF et reset bus'],['SHA-256 référence OpenOCD',sha],['Exemple OpenOCD','303a:1001 • 0xc0 • 500 mA']])
