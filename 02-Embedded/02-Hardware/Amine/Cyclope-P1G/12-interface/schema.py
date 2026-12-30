"""Carte d'interface de mesure. Les connecteurs représentent un banc indépendant."""
from pathlib import Path
src=Path('../08-charge/schema.py').read_text().replace('F1','DVP').replace('/f1/','/dvp/').replace('ref+"nc"','ref+"nc"+str(number)').replace("'p':'power_out'","'p':'power_out','b':'bidirectional'")
exec(src[:src.index('text(20,18,')])
text(20,17,'CYCLOPE   /   GEN 3      •      F3    INTERFACE CAMÉRA',2.8)
text(20,26,'Banc isolé sans nappe    •    A côté ESP sur U1 et U2    •    A côté caméra sur U3    •    DVP bloqué par défaut',1.8)
fp='Package_SO:TSSOP-24_4.4x7.8mm_P0.65mm'
def trans(ref,x,dir2,an,bn):
 conn='V33 GND '+an+' '+dir2+' GND GND '+' '.join(bn.split()[::-1])+' OE_N VIO VIO'
 names='VCCA DIR1 A1 A2 A3 A4 A5 A6 A7 A8 DIR2 GND GND B8 B7 B6 B5 B4 B3 B2 B1 OE_n VCCB VCCB'
 component(ref,'SN74AXC8T245',fp,'C882718','SN74AXC8T245PWR',x,48.26,conn,names,'vi'+'b'*8+'ivv'+'b'*8+'ivv')
trans('U1',55.88,'GND','D0 D1 D2 D3 D4 D5 D6 D7','Y2 Y3 Y4 Y5 Y6 Y7 Y8 Y9')
trans('U2',154.94,'V33','PCLK VSYNC HREF NC XCLK RESET PWDN A8REF','CPCLK CVS CHS B4REF CMCLK CRST CPWDN NC')
component('U3','TCA9406','Package_SO:VSSOP-8_2.3x2mm_P0.5mm','C840107','TCA9406DCUR',251.46,48.26,'SIOD GND VIO CSDA CSCL SCCB_EN V33 SIOC','SDA_B GND VCCA SDA_A SCL_A OE VCCB SCL_B','bvvbbivb')
h='Connector_PinHeader_2.54mm:PinHeader_1x06_P2.54mm_Vertical'
component('J7','COMMANDES',h,'C37208','2.54-1x6P',353.06,48.26,'V33 GND VIO OE_N SCCB_EN GND','V33 GND VIO OE_n SCCB_EN GND','pppoox')
for j,(titre,nets) in enumerate([('ESP 1','D0 D1 D2 D3 D4 D5'),('ESP 2','D6 D7 PCLK VSYNC HREF GND'),('ESP 3','XCLK RESET PWDN SIOD SIOC V33'),('CAM 1','Y2 Y3 Y4 Y5 Y6 Y7'),('CAM 2','Y8 Y9 CPCLK CVS CHS GND'),('CAM 3','CMCLK CRST CPWDN CSDA CSCL VIO')]):
 component('J'+str(j+1),titre,h,'C37208','2.54-1x6P',round(43.18+66.04*j,2),134.62,nets,'1 2 3 4 5 6','xxxxxx')
for j,(net,n) in enumerate([('V33',1),('VIO',2),('V33',3),('VIO',4),('VIO',5),('V33',6)]):
 component('C'+str(n),'100n','Capacitor_SMD:C_0402_1005Metric','C1525','CL05B104KO5NNNC',round(43.18+66.04*j,2),182.88,net+' GND')
for j,nets in enumerate(['V33 OE_N','SCCB_EN GND','V33 PWDN','RESET GND','VIO CPWDN','CRST GND','VIO CSDA','VIO CSCL','V33 SIOD','V33 SIOC','XCLK GND','CMCLK GND']):
 v,code,mpn=('4k7','C25900','0402WGF4701TCE') if j in range(6,10) else ('10k','C25744','0402WGF1002TCE')
 component('R'+str(j+1),v,'Resistor_SMD:R_0402_1005Metric',code,mpn,round(43.18+66.04*(j%6),2),round(203.2+20.32*(j//6),2),nets)
for j,n in enumerate(['A8REF','B4REF']):component('R'+str(13+j),'10k','Resistor_SMD:R_0402_1005Metric','C25744','0402WGF1002TCE',round(251.46+j*66.04,2),99.06,n+' GND')
text(20,247,'Séquence   •   Maintenir OE_N haut et SCCB_EN bas pendant les transitions. Piloter SCCB_EN dans le domaine VIO.')
text(20,255,'Sécurité   •   Vérifier les tensions, fonctions des broches et synchronisations sur charges fictives avant intégration.')
exec(src[src.index('out=Path'):].replace('Charge','Interface').replace('P1G-08b','P1G-12'))
