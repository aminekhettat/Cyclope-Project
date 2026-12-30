from pathlib import Path
src=Path('../08-charge/schema.py').read_text()
for i,name in enumerate(['Nu','Rappel']):
 base=src.replace('/f1/','/en/'+name+'/')
 exec(base[:base.index('text(20,18,')])
 text(20,18,'CYCLOPE   /   GEN 3      •      F7    RÉCEPTION CÔTÉ CONVERTISSEUR    /    '+name,2.7)
 text(20,29,'Banc de simulation électrique     •     le convertisseur est représenté par un point de mesure EN',1.8)
 h='Connector_PinHeader_2.54mm:PinHeader_1x06_P2.54mm_Vertical'
 component('J1','BANC',h,'C37208','2.54-1x6P',66.04,73.66,'SYS GND MR_N PB EN ARM','SYS GND MR_N PB EN ARM','pppppp')
 component('J2','SONDES',h,'C37208','2.54-1x6P',66.04,144.78,'SYS GND MR_N PB EN ARM','SYS GND MR_N PB EN ARM','iiiiii')
 if i:
  component('R41','5k1','Resistor_SMD:R_0402_1005Metric','C25905','0402WGF5101TCE',190.5,73.66,'EN GND')
  component('C41','10n','Capacitor_SMD:C_0402_1005Metric','C318576','CL05B103KA5NNNC',190.5,96.52,'EN GND')
 text(20,205,'Liaison expérimentale    •    le contact 5 reçoit la demande EN. Le contact 6 expose ARM pour observation uniquement.')
 text(20,217,'R41 et C41 à placer contre la broche EN, côté convertisseur.' if i else 'Témoin dégradé    •    ne pas alimenter le produit dans cette configuration.')
 Path('KiCad/'+name).mkdir(exist_ok=True)
 Path('KiCad/'+name+'/'+name+'.kicad_pro').write_text(Path('../08-charge/KiCad/Charge.kicad_pro').read_text().replace('Charge',name))
 s=base[base.index('out=Path'):]
 s=s.replace('KiCad/','KiCad/'+name+'/').replace('Charge',name).replace('P1G-08b','P1G-18').replace('nomenclature.csv','bom-'+name+'.csv').replace('erc.rpt',name+'-erc.rpt').replace('nets.xml',name+'.xml')
 exec(s)
