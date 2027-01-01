"""Comparer la référence firmware historique à la copie de carte auditée."""
import subprocess,re,csv
path='02-Embedded/01-Software/ESP32Cam_Cyclope_III/esp32_s3_ai_camera_vv/esp32_s3_ai_camera_vv.ino'
src=subprocess.check_output(['git','show','756007d:'+path],text=True)
pins={k:int(v) for k,v in re.findall(r'#define\s+(\w+)_GPIO_NUM\s+(-?\d+)',src)}
alias={'SIO-D':'SIOD','SIO-C':'SIOC','MCLK':'XCLK',**{'D'+str(i):'Y'+str(i+2) for i in range(8)}}
rows=[]
for r in csv.DictReader(open('pistes.csv'),delimiter=';'):
 n=r['net'];k=alias.get(n,n)
 if n.startswith('D'):assert f'config.pin_{n.lower()} = {k}_GPIO_NUM;' in src
 rows.append([n,r['J2'],pins[k],int(r['GPIO']),pins[k]==int(r['GPIO'])])
assert len(rows)==len({r[3] for r in rows})==16
assert re.search(r'config.xclk_freq_hz\s*=\s*20000000;',src)
with open('interface.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Signal J2 GPIO_756007d GPIO_cible Identique'.split());w.writerows(rows)
print(sum(r[4] for r in rows),'identiques sur 16')
