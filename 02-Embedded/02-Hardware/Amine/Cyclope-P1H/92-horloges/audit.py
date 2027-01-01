"""Contrôle du pilote lié, sans publier son code ni son objet."""
import re,sys,struct,hashlib,subprocess,tempfile
from pathlib import Path
lib,elf=map(Path,sys.argv[1:])
def tool(name,*args):
 return subprocess.check_output(['xtensa-esp32s3-elf-'+name,*args])
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(lib)=='b0fd40728c2ab3d5ce6ee83615be1315addc0126f824ffd5e0cd11256fddbe1a'
assert sha(elf)=='1cd22e53cd463a8f3c203de144395418a448d9220867518435879a30271d81be'
print('Bibliothèque',sha(lib));print('ELF',sha(elf))
with tempfile.TemporaryDirectory() as work:
 p=Path(work)/'pilote.o'
 def asm(symbol):
  return tool('objdump','-dr','-j','.text.'+symbol,p).decode()
 p.write_bytes(tool('ar','p',lib,'ll_cam.c.obj'))
 for sym in ['ll_cam_config','xclk_timer_conf']:
  txt=asm(sym)
  out=Path(work)/'lit.bin'
  tool('objcopy','-O','binary','-j','.literal.'+sym,p,out)
  offset=out.read_bytes().index(struct.pack('<I',160000000))
  assert '.literal.'+sym+'+'+hex(offset) in txt
  assert 'quos' in txt and re.search(r'slli\s+a9, a9, 9',txt)
  assert re.search(r'movi.n\s+(a\d+), 3\s+.*slli\s+\1, \1, 29',txt)
  print(sym,'constante 160 MHz, division entière, champ 9, sélection 3')
 p.write_bytes(tool('ar','p',lib,'ov3660.c.obj'))
 txt=asm('set_framesize')
 assert '.text.set_pll' in txt
 for mult,div in [(24,8),(30,10)]:
  assert re.search(r'movi.n\s+a12, '+str(mult)+r'\b',txt)
  assert re.search(r'movi.n\s+a9, '+str(div)+r'\b',txt)
  print('set_framesize, constantes présentes',mult,div)
 for sym in ('ll_cam_config','esp32_camera_ov3660_init'):
  assert sym.encode() in tool('nm',elf)
 mp=elf.with_suffix('.map').read_text()
 assert re.search(r'\.text.set_framesize\s+0x[0-9a-f]+\s+0x[0-9a-f]+.*\(ov3660.c.obj\)',mp)
print('Bibliothèque liée et fichier de placement vérifiés, branche exécutée à observer sur carte.')
