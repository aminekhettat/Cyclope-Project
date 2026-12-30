from pathlib import Path
s=Path('Temoin.cir').read_text()
s=s[:s.index('Vusb ')]+'''Vusb usb 0 PWL(0 0 .30 0 .301 1 .31 1 .311 0 .34 0 .341 1 1.1 1 1.101 0 1.5 0 1.501 1 1.51 1 1.511 0 1.53 0 1.531 1)
'''+s[s.index('Vbat '):]
s=s[:s.index('.step param instant')]+'''Vclr clr 0 0
.step param test list 0 1
'''+s[s.index('.param dcabs'):]
s=s.replace('Vkey key 0 PWL(0 0 .1 0 .101 1 {.1+dur} 1 {.101+dur} 0)','Vkey key 0 PWL(0 0 .1 0 .101 {test} {.1+dur} {test} {.101+dur} 0)').replace('.param cas=1','.param cas=8')
s=s[:s.index('.meas tran avant')]+'''.meas tran depart MAX V(rail) FROM 0 TO 1.26
.meas tran retour MAX V(rail) FROM 1.35 TO 3
.meas tran haut MAX V(en) FROM 1.35 TO 3
.end
'''
Path('Cable.cir').write_text(s)
