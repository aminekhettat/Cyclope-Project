"""Contrôle croisé du témoin KiCad et du tableau 2-1 du PICO."""
from pathlib import Path
import csv,sys,re,hashlib
import pcbnew as k
doc=Path(sys.argv[1])
assert hashlib.sha256((doc/'esp32-s3-pico-1.pdf').read_bytes()).hexdigest()=='44daca9121111a9c7df437e18c3c153258a20e68fe57fcd3bd9be593ad162979'
lines=(doc/'esp32-s3-pico-1.txt').read_text().splitlines()
board=k.LoadBoard('../../Cyclope-P1E/Dossier/P1A.kicad_pcb')
f=board.FindFootprintByReference('U4')
pins={p.GetNumber():(p.GetPinFunction(),p.GetNetname()) for p in f.Pads() if p.GetNumber()}
gpio={'DM':19,'DP':20,'TX':43,'RX':44}
dest={1:'AXP_IRQ_RTC',2:'BTN3',38:'ARM_CAM',39:'EN_IO_REQ',40:'LED_CMD',41:'EN_A_REQ',42:'EN_D_REQ',44:'BTN2 ou UART_RX service'}
rows=[]
for num,(name,net) in sorted(pins.items(),key=lambda i:int(i[0])):
 if not name.startswith('IO') and name not in gpio:continue
 io=gpio[name] if name in gpio else int(name[2:])
 if io in (35,36,37):
  assert net.startswith('unconnected')
  continue
 n=io+5 if io<=14 else io+6 if io<=21 else io+5 if io<=40 else io+6 if io<47 else 84-io
 match=[line for line in lines[430:535] if re.search(r'\b'+str(n)+r'\s+I/O/T',line) and re.search(r'\bGPIO'+str(io)+r'\b',line)]
 assert len(match)==1,(io,n,match)
 rows.append([num,net,io,n,dest.get(io,net),'ADC1' if io in range(1,11) else 'ADC2' if io in range(11,21) else ''])
assert len(set(x[3] for x in rows))==len(rows)==33
assert {x[2] for x in rows}==set(range(22))|set(range(38,49))
with open('broches.csv','w') as stream:
 w=csv.writer(stream,delimiter=';',lineterminator='\n')
 w.writerow('Pad_WROOM Témoin GPIO Pad_PICO Cible_étude Convertisseur'.split());w.writerows(rows)
print(len(rows),'GPIO, sans les trois réservés à la PSRAM octale.')
