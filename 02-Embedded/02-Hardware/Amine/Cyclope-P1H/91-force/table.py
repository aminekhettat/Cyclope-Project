"""Contrôler la présence de la table d'initialisation OV3660 dans l'ELF local."""
import hashlib,sys,struct,subprocess,tempfile
from pathlib import Path
lib,elf=map(Path,sys.argv[1:3])
def call(name,*args):
 return subprocess.check_output(['xtensa-esp32s3-elf-'+name,*args])
with tempfile.TemporaryDirectory() as t:
 p=Path(t)/'ov3660.o'
 p.write_bytes(call('ar','p',lib,'ov3660.c.obj'))
 line,=[l.split() for l in call('objdump','-t',p).decode().splitlines() if l.endswith(' sensor_default_regs')]
 addr,section,size=int(line[0],16),line[-3],int(line[-2],16)
 target=Path(t)/'table.bin'
 call('objcopy','-O','binary','-j',section,p,target)
 table=target.read_bytes()[addr:addr+size]
 assert len(table)==size and size>=32 and size%4==0
 binary=elf.read_bytes()
 assert binary.count(table)==1 and b'esp32_camera_ov3660_init' in call('nm',elf)
 assert hashlib.sha256(table).hexdigest()=="2541519563d0bece5b13469223c5115fa9030fb9c0a669bd02a834146ce36a8c"
 if len(sys.argv)==4:Path(sys.argv[3]).write_bytes(table)
 for name,data in [('bibliothèque',lib.read_bytes()),('objet OV3660',p.read_bytes()),('ELF',binary)]:
  print(name,hashlib.sha256(data).hexdigest())
 print('Table complète retrouvée une fois dans ELF, taille',len(table))
 for i,(r,v) in enumerate(struct.iter_unpack('<HH',table)):
  if r in (0x3008,0x3017,0x3018,0x302c,0x4202,0xffff,0x0):print(i,hex(r),hex(v))
