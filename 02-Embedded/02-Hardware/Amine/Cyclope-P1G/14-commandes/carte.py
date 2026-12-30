"""PCB 34 × 8 × 1 mm sur 2 couches. Masse continue au verso."""
from pathlib import Path
src=Path('../06-relachement/cuivre.py').read_text().replace('Verrou','Touches').replace('W,H=48,32','W,H=34,8')
exec(src[:src.index('xy={')])
xy={'J1':(1.7,4)}
for i,x in enumerate([28.5,18.5,8.5],1):
 xy['SW'+str(i)]=(x,4);xy['D'+str(i)]=(x-4.1,4.8);xy['R'+str(i)]=(x-4.1,3.2)
s=src[src.index('root=ET'):src.index('  x,y=k.ToMM(pad')]
exec(s.replace("'/usr/share/kicad/footprints/'+lib","('KiCad/' if lib=='Boutons' else '/usr/share/kicad/footprints/')+lib"))
board.GetDesignSettings().SetBoardThickness(mm(1))
def fil(n,*points,w=.25):
 for a,b in zip(points,points[1:]):
  t=k.PCB_TRACK(board);t.SetLayer(k.F_Cu);t.SetNet(nets['/'+n]);t.SetStart(pos(*a));t.SetEnd(pos(*b));t.SetWidth(mm(w));board.Add(t)
def via(x,y):
 v=k.PCB_VIA(board);v.SetPosition(pos(x,y));v.SetWidth(mm(.55));v.SetDrill(mm(.3));v.SetNet(nets['/GND']);v.SetLayerPair(k.F_Cu,k.B_Cu);board.Add(v)
fil('PB',(1.7,1.2),(2.65,1.2),(3,.85),(22.9,.85),(23.89,1.84),(23.89,3.2))
fil('BTN2',(1.7,3.44),(2.7,3.44),(4.44,1.7),(12.9,1.7),(13.89,2.69),(13.89,3.2))
fil('BTN3',(1.7,5.68),(2.85,5.68),(3.59,4.94),(3.59,3.50),(3.89,3.2))
for i,x in enumerate([28.5,18.5,8.5],1):
 n='KEY'+str(i)
 fil(n,(x-3.59,3.2),(x-2.05,3.2),(x+2.05,3.2),w=.35)
 fil(n,(x-3.59,3.2),(x-3.59,3.7),(x-4.45,4.56),(x-4.45,4.8),w=.26)
 fil('GND',(x-3.75,4.8),(x-2.05,4.8),(x+2.05,4.8),w=.4)
 fil('GND',(x-3.75,4.8),(x-3.75,5.62),w=.4)
 for a in [-3.75,-2.95,2.95]:via(x+a,5.62)
for y in [2.32,4.56,6.8]:
 fil('GND',(1.7,y),(2.98,y),w=.32);via(2.98,y)
def save():k.SaveBoard('KiCad/Touches.kicad_pcb',board)
exec(src[src.index('for layer in (k.F_Cu,k.B_Cu):'):])
