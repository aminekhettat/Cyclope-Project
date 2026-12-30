"""Ajouter la supervision de SYS au verrou 06 et comparer l'alimentation brute et régulée."""
from pathlib import Path
src=Path('../06-relachement/schema.py').read_text().replace("'p':'power_out'","'p':'power_out','d':'open_collector'")
for reg in range(4):
 name=('Brut','Regule','Dix','Protege')[reg]
 folder=Path('KiCad',name);folder.mkdir(parents=True,exist_ok=True)
 s=src[:src.index('text(20,247,')].replace('Verrou',name)
 s=s.replace('AON GND SAFE PB EN ARM','SYS GND MR_N PB EN ARM').replace('VCC GND VALID BOUTON EN ARM','SYS GND MR_N BOUTON EN ARM').replace('ppoxii','ppxxii').replace('2,8 à 3,2 V','SYS 3,2 à 4,4 V').replace('110,titre','104,titre').replace('124.46+row*20.32','116.84+row*15.24')
 if reg>=2:s=s.replace('R7 10k','R7 1k').replace('R9 100k','R9 10k' if reg==2 else 'R9 5k1').replace('C4 1n','C4 10n').replace("res={'100k'","res={'5k1':('0402WGF5101TCE','C25905'),'100k'")
 if not reg:s=s.replace('AON','SYS')
 exec(s)
 text(20,207,'10    Supervision    •    '+name)
 component('U4','TPS3808G33','Package_TO_SOT_SMD:SOT-23-6','C43698','TPS3808G33DBVR',55.88,228.6,'SAFE GND MR_N CT SYS SYS','RESET_n GND MR_n CT SENSE VDD','dvi xiv'.replace(' ',''))
 if reg:
  component('U5','TLV75528P','Package_TO_SOT_SMD:SOT-23-5','C2868951','TLV75528PDBVR',147.32,228.6,'SYS GND SYS NC AON','IN GND EN NC OUT','vvixp')
 for j,(r,v,net) in enumerate([('R13','10k',('AON' if reg else 'SYS')+' SAFE'),('R14','100k','SYS CT'),('C11','100n','SYS GND')]+([('C12','2u2','SYS GND'),('C13','2u2','AON GND')] if reg else [])):
  mpn,code=(res if r[0]=='R' else cap)[v]
  fp=('Resistor' if r[0]=='R' else 'Capacitor')+'_SMD:'+r[0]+'_0402_1005Metric'
  component(r,v,fp,code,mpn,round(226.06+66.04*(j%3),2),round(218.44+17.78*(j//3),2),net)
 text(20,256,'J1.3    •    MR_N à drain ouvert, actif bas. Observer ARM et EN à vide. Ne pas raccorder directement à VBUS.')
 text(20,265,'Défaut    •    Vérifier la tension SYS, la remise à zéro, le relâchement du bouton et la disparition des alimentations en aval.')
 (folder/(name+'.kicad_pro')).write_text(Path('../06-relachement/KiCad/Verrou.kicad_pro').read_text().replace('Verrou',name))
 s=src[src.index('out=Path'):].replace('KiCad/','KiCad/'+name+'/').replace('Verrou',name).replace('P1G-06','P1G-13').replace('nomenclature.csv','bom-'+name+'.csv').replace('erc.rpt',name+'-erc.rpt').replace('nets.xml',name+'.xml')
 exec(s)
