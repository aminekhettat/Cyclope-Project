"""Banc de charges fictives, réutilise le générateur graphique commun à l'étude."""
from pathlib import Path
base=Path('../08-charge/schema.py').read_text().replace('F1','F3').replace('/f1/','/f3/').replace("'p':'power_out'","'p':'power_out','d':'open_collector'")
for io in (18,28,0):
 name='VIO'+str(io) if io else 'Interne'
 Path('KiCad/'+name).mkdir(exist_ok=True)
 exec(base[:base.index('text(20,18,')])
 text(20,18,'CYCLOPE   /   GEN 3      •      F3    ALIMENTATIONS CAMÉRA    /    '+name,2.7)
 text(20,27,'Charges fictives uniquement    •    Séquenceur de laboratoire externe    •    Interdiction de connecter la nappe caméra',1.8)
 h='Connector_PinHeader_2.54mm:PinHeader_1x06_P2.54mm_Vertical'
 component('J1','SÉQUENCE',h,'C37208','2.54-1x6P',45.72,55.88,'V33 GND CAM_REQ EIO EANA ECORE' if io else 'V33 GND CAM_REQ EIO EANA NC','V33 GND CAM_REQ EIO EANA ECORE' if io else 'V33 GND CAM_REQ EIO EANA NC','ppoooo' if io else 'ppooox')
 component('U1','TPS2553-1','Package_TO_SOT_SMD:SOT-23-6','C111738','TPS2553DBVR-1',127,55.88,'V33 GND CAM_REQ FAULT_N ILIM PRE','IN GND EN FAULT_n ILIM OUT','vvidxp')
 for j,(r,code,suf,out,en) in enumerate([('U2','C2877863' if io!=28 else 'C2868951',str(io or 18),'VIO','EIO'),('U3','C2868951','28','AVDD','EANA'),('U4','C2867152','15','DVDD','ECORE')]):
  if not io and j==2:continue
  component(r,'TLV755'+suf+'P','Package_TO_SOT_SMD:SOT-23-5',code,'TLV755'+suf+'PDBVR',round(208.28+78.74*j,2),55.88,'PRE GND '+en+' NC '+out,'IN GND EN NC OUT','vvixp')
 component('J2','MESURES',h,'C37208','2.54-1x6P',45.72,116.84,'GND VIO AVDD DVDD PRE FAULT_N' if io else 'GND VIO AVDD NC PRE FAULT_N','GND VIO AVDD DVDD PRE FAULT_n' if io else 'GND VIO AVDD NC PRE FAULT_n','xiiiii')
 text(20,42,'1     Commandes')
 text(100,42,'2     Limitation commune')
 text(180,42,'3     Logique')
 text(260,42,'4     Analogique')
 text(340,42,'5     Cœur' if io else 'Cœur interne au module')
 text(20,102,'6     Charge électronique')
 catalog={'100k':('0402WGF1003TCE','C25741'),'47k':('0402WGF4702TCE','C25792'),'10k':('0402WGF1002TCE','C25744'),'1u':('CL05A105KA5NQNC','C52923'),'2u2':('CL05A225MQ5NSNC','C12530')}
 for j,lst in enumerate([['R1 100k CAM_REQ GND','R2 10k V33 FAULT_N','R3 100k ILIM GND','C1 1u V33 GND','C2 2u2 PRE GND'],['R5 100k EIO GND','C3 1u PRE GND','C4 2u2 VIO GND'],['R6 100k EANA GND','C5 1u PRE GND','C6 2u2 AVDD GND'],['R7 100k ECORE GND','C7 1u PRE GND','C8 2u2 DVDD GND']]):
  if not io and j==3:continue
  for row,part in enumerate(lst):
   r,v,p,q=part.split();t=r[0];fp={'R':'Resistor','C':'Capacitor'}[t]+'_SMD:'+t+'_0402_1005Metric'
   mpn,code=catalog[v]
   component(r,v,fp,code,mpn,round(127+78.74*j,2),round(104.14+row*20.32,2),p+' '+q)
 text(20,231,'Séquence   •    CAM_REQ puis EIO, EANA et ECORE. Vérifier la tension à chaque étape. Désactiver les rails en sens inverse avant CAM_REQ.' if io else 'Séquence   •    CAM_REQ puis EIO et EANA. Aucun régulateur de cœur externe. Retour en sens inverse.')
 text(20,242,'Défaut   •    Observer FAULT_N. Le disjoncteur commun ne protège pas le cœur contre la défaillance en court-circuit de son régulateur.' if io else 'Attention    •    J1.6 et J2.4 du banc restent libres. Ne pas réutiliser le faisceau du montage à trois rails.')
 text(20,253,'Limites   •    J2 de ce banc est un connecteur de mesure à six broches. Ces repères sont locaux et ne désignent pas le connecteur du monobloc.')
 Path('KiCad/'+name+'/'+name+'.kicad_pro').write_text(Path('../08-charge/KiCad/Charge.kicad_pro').read_text().replace('Charge',name))
 s=base[base.index('out=Path'):]
 s=s.replace('KiCad/','KiCad/'+name+'/').replace('Charge',name).replace('P1G-08b','P1G-11b').replace('nomenclature.csv','bom-'+name+'.csv').replace('erc.rpt',name+'-erc.rpt').replace('nets.xml',name+'.xml')
 exec(s)
