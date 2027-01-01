"""Relecture raster indépendante des six tracés du témoin aux deux résolutions."""
from pathlib import Path
import tempfile,subprocess,csv,re,gi
gi.require_version("GdkPixbuf","2.0")
from gi.repository import GdkPixbuf
src=Path('../../Cyclope-P1E/Dossier/P1A.kicad_pcb')
def raster(p,scale):
 w,h=map(float,re.search('width="([0-9.]+)mm" height="([0-9.]+)mm"',p.read_text()).groups())
 pix=GdkPixbuf.Pixbuf.new_from_file_at_scale(str(p),round(w*scale),round(h*scale),False)
 assert pix.get_n_channels()==4 and pix.get_rowstride()==4*pix.get_width()
 data=pix.get_pixels()
 assert set(data[::4])<={0,255} or len(set(data[::4]))>1
 import numpy as np
 pixels=np.frombuffer(data,dtype=np.uint8).reshape((-1,4))
 return np.dot(1-pixels[:,0]/255.,pixels[:,3]/255.)*w*h/len(pixels)
with tempfile.TemporaryDirectory() as t,open('traces.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Couche pixels_mm Dessin_mm2 Polygones_mm2 Écart_pct'.split())
 for row in csv.DictReader(open('cuivre.csv'),delimiter=';'):
  layer=row['Couche'];p=Path(t)/'controle.svg'
  subprocess.run(['kicad-cli','pcb','export','svg','--mode-single','--page-size-mode','2','--black-and-white','--exclude-drawing-sheet','--drill-shape-opt','2','-l',layer,'-o',p,src],capture_output=True,check=True)
  area=float(row['Net_mm2'])
  for scale in [40,80]:
   a=raster(p,scale)
   out=[layer,scale,round(a,4),round(area,4),round(100*(a/area-1),4)]
   w.writerow(out);print(out,flush=True)
