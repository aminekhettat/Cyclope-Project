"""Modèle hôte des enregistrements et du basculement. Ne flashe aucun appareil."""
from pathlib import Path
import csv,struct,zlib
from itertools import product
parts={}
end=0x9000
for name,typ,sub,off,sz,_ in csv.reader(Path('partitions.csv').read_text().splitlines()[1:]):
    lo,size=int(off,16),int(sz,16)
    assert lo>=end and lo%(65536 if typ=='app' else 4096)==0
    end=lo+size
    parts[name]=size
assert end<=2**24 and parts['otadata']==8192
print('Libre',2**24-end)
blank=b'\xff'*128
def record(n):
    payload=struct.pack('<QII',n,100+n,1).ljust(120,b'\0')
    return payload+struct.pack('<I',zlib.crc32(payload))+b'DTC1'
def read(b):
    if b[-4:]!=b'DTC1' or zlib.crc32(b[:120])!=struct.unpack('<I',b[120:124])[0]:return None
    return struct.unpack('<Q',b[:8])[0]
def write(mem,n):
    pos=(n-1)%len(mem)
    if pos%32==0:mem[pos:pos+32]=[blank]*32
    assert mem[pos]==blank
    mem[pos]=record(n)
def history(mem,limit):
    return sorted(i for i in map(read,mem) if i is not None)[-limit:]
def ring(name,depth):
    mem=[blank]*(parts[name]//128)
    assert len(mem)==depth+32
    stop=3*len(mem)
    for n in range(1,stop+1):write(mem,n)
    wanted=list(range(stop-depth+1,stop+1))
    assert history(mem,depth)==wanted
    for erased in range(33):
        image=[blank]*erased+mem[erased:]
        assert history(image,depth)==wanted
    mem[:32]=[blank]*32
    candidate=record(stop+1)
    for cut in range(129):
        mem[0]=candidate[:cut]+blank[cut:]
        assert history(mem,depth)==(wanted[1:]+[stop+1] if cut==128 else wanted)
    for bit in range(1024):
        corrupt=bytearray(candidate)
        corrupt[bit//8]^=1<<(bit%8)
        assert read(corrupt) is None
    print(name,depth,stop,'écritures, 33 effacements partiels, 129 coupes, 1024 bits')
ring('journal',4096)
ring('critical',128)
def ota(auth,hw,energy,version,health,cut):
    active='A'
    if not (auth and hw and energy and version):return active,'refus'
    if cut in ('réception','écriture','vérification'):return active,'incomplète'
    if cut in ('sélection','premier boot','test') or not health:return active,'repli demandé'
    return 'B','validée'
with open('ota.csv','w') as f:
    w=csv.writer(f,delimiter=';',lineterminator='\n')
    w.writerow(['Signature','Cible','Énergie','Version','Autotest','Coupure','Image visée','Sortie'])
    for flags in product([0,1],repeat=5):
        for cut in ['réception','écriture','vérification','sélection','premier boot','test','après validation','aucune']:
            active,reason=ota(*flags,cut)
            assert (active=='B')==(all(flags) and cut in ('après validation','aucune'))
            w.writerow([*flags,cut,active,reason])
print('256 transitions OTA, exigences de sélection')
