"""Contrôle du câblage externe sur les trois PCB relus, avant réalisation."""
import pcbnew as k
def pcb(src):return k.LoadBoard('../'+src+'.kicad_pcb')
def part(b,r):
 f=b.FindFootprintByReference(r)
 return f.GetValue(),[f.FindPadByNumber(str(i+1)).GetNetname().split('/')[-1] for i in range(len(f.Pads()))]
v=pcb('90-fronts/KiCad/Protege')
t=pcb('21-humidite/KiCad/Limite/Touches')
for b,r in [(v,'U5'),(v,'R1'),(v,'C1'),(t,'R1')]:print(r,part(b,r))
for f in v.GetFootprints():
 if f.GetReference().startswith('C'):print(f.GetReference(),part(v,f.GetReference()))
assert part(v,'U5')==('TLV75528P',['SYS','GND','SYS','unconnected-(U5-NC-Pad4)','AON'])
assert part(v,'R1')==('330',['AON','PB']) and part(t,'R1')==('68',['PB','KEY1'])
assert {p.GetNetname().split('/')[-1] for p in t.FindFootprintByReference('SW1').Pads() if p.GetNumber()}=={'KEY1','GND'}
assert part(v,'C1')==('100n',['PB','GND'])
for rail,val in [('SYS',2300),('AON',2800)]:
 total=sum({'100n':100,'2u2':2200}[part(v,'C'+str(i))[0]] for i in range(1,19) if i!=10 and part(v,'C'+str(i))[1]==[rail,'GND'])
 print(rail,total,'nF')
 assert total==val
for n,mid in [('100-rearmement','MIL_B'),('102-milieu','MIL_A')]:
 b=pcb(n+'/KiCad/Depart')
 for i,pins in enumerate([['PLUS','MIL_A'],['MIL_A','MOINS'],['PLUS',mid],[mid,'MOINS']]):
  assert part(b,'C'+str(4+i))==('10u',pins)
 print(n,mid)
