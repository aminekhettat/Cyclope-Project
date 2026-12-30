"""Générer les deux schémas issus du banc 08, avec contrôle du brochage."""
from pathlib import Path
base=Path('../08-charge/schema.py').read_text()
for reg in (False,True):
 s=base[:base.index("text(20,226,")]
 s=s.replace('IN GND SYS CE_N USB500 GND','IN GND SYS BLOCK USB500 GND').replace('IN GND SYS VALID_N USB500 GND','IN GND SYS STOP_N USB500 GND').replace("'ppioox'","'ppixox'").replace('Validation CE_N par le banc uniquement.','STOP_N ouvert ou à la masse.').replace('Charge inhibée par défaut','Émulation thermique externe')
 s=s.replace("'p':'power_out'","'p':'power_out','d':'open_collector'")
 exec(s)
 text(20,211,'11    Surveillance de TS')
 component('U3','LM393LV','Package_SO:VSSOP-8_3x3mm_P0.65mm','C3659248','LM393LVDGKR',55.88,228.6,'BLOCK HOT TS GND COLD TS BLOCK IN','OUT1 IN1- IN1+ GND IN2+ IN2- OUT2 VCC','diiviidv')
 component('Q1','2N7002','Package_TO_SOT_SMD:SOT-23','C8545','2N7002',137.16,228.6,'GATE GND CE_N','G S D','ixd')
 if reg:
  component('U4','LM4040B25','Package_TO_SOT_SMD:SOT-23','C701880','LM4040B25IDBZR',137.16,259.08,'REF25 GND GND','K A AUX','xxx')
 catalog.update({'100k':('0402WGF1003TCE','C25741'),'15k':('0402WGF1502TCE','C25756'),'2u2':('CL05A225MQ5NSNC','C12530')})
 div=['R13 10k REF25 COLD','R14 10k COLD MIL','R15 10k MIL HOT','R16 5k1 HOT BAS','R22 1k BAS GND','R21 2k2 IN REF25'] if reg else ['R13 100k IN COLD','R14 15k COLD MIL','R15 15k MIL HOT','R16 15k HOT GND']
 others=['R17 47k IN GATE','R18 100k GATE RET','R19 100k RET GND','R20 2k2 GATE BLOCK','C5 2u2 GATE GND','C6 100n IN GND']
 for j,part in enumerate(div+others):
  r,v,p,q=part.split();t=r[0]
  fp={'R':'Resistor','C':'Capacitor'}[t]+'_SMD:'+t+'_0402_1005Metric'
  mpn,code=catalog[v]
  component(r,v,fp,code,mpn,round(200.66+55.88*(j//3),2),round(218.44+(j%3)*17.78,2),p+' '+q)
 name='Reference' if reg else 'Direct'
 Path('KiCad/'+name+'.kicad_pro').write_text(Path('../08-charge/KiCad/Charge.kicad_pro').read_text().replace('Charge',name))
 s=base[base.index('out=Path'):]
 s=s.replace('Charge',name).replace('P1G-08b','P1G-09b'+name).replace('nomenclature.csv','bom-'+name+'.csv').replace('erc.rpt',name+'-erc.rpt')
 exec(s)
