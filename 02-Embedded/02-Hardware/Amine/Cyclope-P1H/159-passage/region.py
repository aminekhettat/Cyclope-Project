import sys
sys.path.insert(0,'../156-distribution')
from cuivre4 import *
base=Path('../157-camera/Essai')
file='Cyclope.kicad_pcb'
nets=['SDA','EN_CORE','GPIO13','GPIO12','ESP_EN']
if __name__=='__main__':
 b=k.LoadBoard(str(base/file))
 with open('Region.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n')
  for t in b.GetTracks():
   v=isinstance(t,k.PCB_VIA)
   a,c=xy(t.GetStart()),xy(t.GetEnd())
   if min(a[0],c[0])>123 or max(a[0],c[0])<100 or max(a[1],c[1])<79.9:continue
   w.writerow([t.GetNetname(),'via' if v else b.GetLayerName(t.GetLayer()),*a,*c,(t.GetWidth(k.F_Cu) if v else t.GetWidth())/1e6])
