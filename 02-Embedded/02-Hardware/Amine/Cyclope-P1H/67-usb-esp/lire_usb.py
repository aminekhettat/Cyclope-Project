"""Lecture seule des descripteurs du contrôleur Serial/JTAG sur l’hôte Linux."""
import sys,json
from pathlib import Path
def configurations(blob):
 if len(blob)<18 or blob[:2]!=bytes((18,1)):raise ValueError('Descripteur périphérique incomplet')
 n=blob[17]
 out=[]
 i=18
 while i<len(blob):
  if i+9>len(blob) or blob[i:i+2]!=bytes((9,2)):raise ValueError('Configuration incomplète')
  size=int.from_bytes(blob[i+2:i+4],'little')
  if size<9 or i+size>len(blob):raise ValueError('Longueur de configuration invalide')
  out.append(dict(numero=blob[i+5],autoalim=bool(blob[i+7]&128 and blob[i+7]&64),mA=2*blob[i+8]))
  i+=size
 if len(out)!=n:raise ValueError('Nombre de configurations incohérent')
 return out
def capture(root):
 for d in root.iterdir():
  if not (d/'idVendor').exists():continue
  def read(name):return (d/name).read_text().strip()
  if read('idVendor')!='303a' or read('idProduct')!='1001':continue
  yield dict(port=d.name,revision=read('bcdDevice'),actuelle=read('bConfigurationValue'),
   configurations=configurations((d/'descriptors').read_bytes()))
if __name__=='__main__':
 results=list(capture(Path('/sys/bus/usb/devices')))
 print(json.dumps(results,indent=2))
 sys.exit(0 if results else 2)
