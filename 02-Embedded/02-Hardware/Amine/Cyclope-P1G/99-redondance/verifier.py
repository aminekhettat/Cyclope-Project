"""Contrôle du coupon sur la carte relue indépendamment du placement."""
import pcbnew as k,csv
from collections import Counter
b=k.LoadBoard('KiCad/Depart.kicad_pcb')
def pad(r,n='1'):return b.FindFootprintByReference(r).FindPadByNumber(n)
dec={'SYS':'J1 U2.1 U1.4 U1.6 U1.7 U1.9 C1 C2 R3','GND':'J2 U1.8 U1.10 U2.2 R2.2 R6.2 C1.2 C2.2 C3.2','MES':'U2.6 U2.5 J6 R7 R1','SYS_V':'R8 R1.2 J3','PLUS':'U1.1 R7.2 C4','MOINS':'U1.2 R8.2 C4.2','LIM':'U1.3 R2','ALERTE':'U1.5 R4.2 R5 J4','RETARD':'R3.2 R4 C3','ON':'U2.3 R5.2 R6 J5'}
double=bool(b.FindFootprintByReference('C6'))
dec.update(MOINS='U1.2 R8.2 C5.2',MIL_A='C4.2 C5')
if double:
 dec['PLUS']+=' C6'
 dec['MOINS']+=' C7.2'
 dec['MIL_B']='C6.2 C7'
for n,pts in dec.items():
 for rp in pts.split():assert pad(*rp.split('.')).GetNetname()=='/'+n,rp
assert 'unconnected' in pad('U2','4').GetNetname()
assert len(b.GetFootprints())==21+2*double
for n in ('SYS_V','MES','LIM','PLUS','MOINS'):
 lines=[t for t in b.GetTracks() if t.GetNetname()=='/'+n]
 assert all(not isinstance(t,k.PCB_VIA) and t.GetLayer()==k.F_Cu for t in lines)
 print(n,round(sum(t.GetLength() for t in lines)/1e6,3),'mm de cuivre, dérivations incluses')
print('Vias',sum(isinstance(t,k.PCB_VIA) for t in b.GetTracks()))
def read(n):return list(csv.DictReader(open(n+'.csv',encoding='utf-8-sig'),delimiter=';'))
codes=Counter(x['LCSC'] for x in read('nomenclature') if x['LCSC'])
a=read('catalogue')
assert len(a)==15+2*double and len(codes)==12 and Counter(x['code'] for x in a)==codes
assert all(x['lu']==x['attendu'] and x['etat']=='InStock' for x in a)
print('USD hors montage',sum(float(x['min_USD']) for x in a),sum(float(x['max_USD']) for x in a))
old={r['Repère']:r for r in read('../../98-filtrage/nomenclature')}
new={r['Repère']:r for r in read('nomenclature')}
assert set(new)-set(old)==({'C5','C6','C7'} if double else {'C5'})
assert {r for r in old if old[r]!=new[r]}=={'C4'}
assert new['U2']['LCSC']=='C2149796'
