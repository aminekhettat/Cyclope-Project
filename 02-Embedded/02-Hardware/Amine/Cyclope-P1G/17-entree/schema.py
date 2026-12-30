import shutil
from pathlib import Path
src=Path('../08-charge/schema.py').read_text()
for i,name in enumerate(['Origine','Filtre','Amorti','Reservoir']):
 base=src.replace('/f1/','/entree/'+name+'/')
 exec(base[:base.index('text(20,18,')])
 text(20,18,'CYCLOPE   /   GEN 3      •      F1    ÉTUDE DE LA PROTECTION AMONT    /    '+name,2.7)
 text(20,30,'Schéma de comparaison   •   sans eFuse ni charge   •   transitoire positif uniquement   •   aucun essai destructif sur appareil',1.8)
 text(20,51,'1   Source et points de mesure')
 h='Connector_PinHeader_2.54mm:PinHeader_1x06_P2.54mm_Vertical'
 component('J1','BANC',h,'C37208','2.54-1x6P',66.04,73.66,'USB5 GND USB5 GND USB5 GND','SOURCE GND SONDE GND SORTIE GND','ppiiii')
 text(140,51,'2   Écrêtage')
 if i:
  component('U5','TVS2200','Package_DFN_QFN:DFN-6-1EP_2x2mm_P0.65mm_EP1x1.6mm','C523793','TVS2200DRVR',182.88,73.66,'GND GND GND USB5 USB5 USB5 GND','GND GND GND IN IN IN EP')
 else:
  component('D5','TPD1E10B06','P1A:DPY0002','C48260','TPD1E10B06DPYR',182.88,73.66,'USB5 GND')
 text(260,51,'3   Capacité locale')
 def cap(r,x,y,n):
  component(r,'1u 50V','Capacitor_SMD:C_1206_3216Metric','C1848','CL31B105KBHNNNE',x,y,n+' GND')
 if i:cap('C36',299.72,73.66,'USB5')
 else:component('C36','220n 25V','Capacitor_SMD:C_0402_1005Metric','C326836','CC0402KRX5R8BB224',299.72,73.66,'USB5 GND')
 if i>=2:
  text(140,126,'4   Amortissement parallèle')
  component('R40','1R','Resistor_SMD:R_1206_3216Metric','C17928','1206W4F100KT5E',182.88,147.32,'USB5 RC')
  if i==2:cap('C40',299.72,147.32,'RC')
  else:component('C40','4u7 50V','Capacitor_SMD:C_1206_3216Metric','C51205','CL31B475KBHNNNE',299.72,147.32,'RC GND')
 text(20,200,'J1    •    1 et 2 pour la source limitée. 3 et 4 pour observer USB5. 5 et 6 matérialisent la frontière avec le circuit de coupure.')
 text(20,212,'Fonction    •    Mesurer la tension, les deux pentes et la pointe de courant au branchement. Vérifier le pouvoir impulsionnel des composants.')
 text(20,224,'Limite    •    La coordination avec le TPS259474L reste ouverte. Empreintes indicatives uniquement.')
 Path("KiCad/"+name).mkdir(exist_ok=True)
 if not i:
  orig=Path("../16-paire/KiCad")
  for file in ("P1A.pretty/DPY0002.kicad_mod","fp-lib-table"):
   target=Path("KiCad/Origine")/file
   target.parent.mkdir(exist_ok=True)
   shutil.copyfile(orig/file,target)
 Path('KiCad/'+name+'/'+name+'.kicad_pro').write_text(Path('../08-charge/KiCad/Charge.kicad_pro').read_text().replace('Charge',name))
 s=base[base.index('out=Path'):]
 s=s.replace('KiCad/','KiCad/'+name+'/').replace('Charge',name).replace('P1G-08b','P1G-17').replace('nomenclature.csv','bom-'+name+'.csv').replace('erc.rpt',name+'-erc.rpt').replace('nets.xml',name+'.xml')
 exec(s)
