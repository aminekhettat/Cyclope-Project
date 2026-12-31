"""Contrôle du câblage externe sur les trois PCB relus, avant réalisation."""
import pcbnew as k
def board(n):return k.LoadBoard('../'+n+'.kicad_pcb')
p=board('90-fronts/KiCad/Marge/Principal')
v=board('90-fronts/KiCad/Protege')
c=board('100-rearmement/KiCad/Depart')
def nets(b,r):
 fp=b.FindFootprintByReference(r)
 return [fp.FindPadByNumber(str(i+1)).GetNetname().split('/')[-1] for i in range(len(fp.Pads()))]
for b,r in [(p,'J4'),(v,'J1'),(c,'J1'),(c,'J3'),(p,'R42'),(v,'R7'),(p,'Q2'),(p,'R43'),(p,'U3'),(c,'U1')]:print(r,nets(b,r))
assert nets(p,'J4')==['SYS','GND','MR_N','PB','RUN_EN','INH']
assert nets(v,'J1')==['SYS','GND','MR_N','PB','EN','INH']
assert [nets(c,'J'+str(i))[0] for i in range(1,8)]==['SYS','GND','SYS_V','ALERTE','ON','MES','RAZ']
assert nets(p,'U3')[0::9]==['RUN_EN','SYS'] and nets(p,'U3')[5]=='V33'
assert nets(p,'R42')==nets(p,'C42')==['SYS','INH']
assert nets(p,'Q2')==['INH','GND','DRAIN'] and nets(p,'R43')==['RUN_EN','DRAIN']
assert nets(v,'R7')==['RUN','EMIT'] and nets(v,'D5')==['EN','EMIT']
assert nets(c,'R1')==['MES','SYS_V'] and nets(c,'U1')[5]=='RAZ'
print('Intercaler le coupon uniquement sur le conducteur 1. Pas de pont direct P.J4.1 vers V.J1.1.')
