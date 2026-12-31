"""Contrôler le raccordement mécanique et électrique indépendamment du générateur."""
import pcbnew as k,csv,math
from collections import Counter
b=k.LoadBoard('KiCad/Jauge.kicad_pcb')
def pad(r,n='1'):return b.FindFootprintByReference(r).FindPadByNumber(n)
for n,pts in {'PACK':'J1 U1.C3 C1','SRX':'J2 U1.C2','GND':'J3 U1.B2 U1.C1 R2.2 R3.2 R4.2 C1.2 C2.2','SDA':'J4 R3 U1.A2','SCL':'J5 R4 U1.A3','BIN':'U1.B1 R2','GP':'U1.A1 R1','VDD':'U1.B3 C2 R1.2'}.items():
 for rp in pts.split():assert pad(*rp.split('.')).GetNetname()=='/'+n,rp
for i,r in enumerate('ABC'):
 for j in range(3):
  p=pad('U1',r+str(j+1))
  assert tuple(k.ToMM(p.GetSize()))==(.245,.245)
  assert tuple(k.ToMM(p.GetPosition()))==(111.5+.5*j,88.5+.5*i)
assert len(b.GetFootprints())==12
def read(n):return list(csv.DictReader(open(n+'.csv',encoding='utf-8-sig'),delimiter=';'))
codes=Counter(x['LCSC'] for x in read('nomenclature') if x['LCSC'])
a=[x for x in read('catalogue') if x['code'] in codes]
assert len(a)==len(codes)==5
for x in a:assert x['etat']=='InStock' and int(x['unite_comparee'])==codes[x['code']] and x['attendu']==x['lu']
print('USD',*[round(sum(codes[x['code']]*float(x[p]) for x in a),4) for p in ['min_USD','max_USD']])
total=0
for n in ['/PACK','/SRX']:
 lines=[t for t in b.GetTracks() if t.GetNetname()==n]
 assert all(not isinstance(t,k.PCB_VIA) and t.GetLayer()==k.F_Cu for t in lines)
 squares=sum(t.GetLength()/t.GetWidth() for t in lines)
 print(n,round(sum(t.GetLength() for t in lines)/1e6,3),'mm',round(squares,3),'carrés')
 total+=squares
for ep in (25,35):
 for temp in (20,70):
  print(ep,temp,round(1.724e-8*(1+.00393*(temp-20))*total/(ep*1e-6)*1000,3),'mΩ')
