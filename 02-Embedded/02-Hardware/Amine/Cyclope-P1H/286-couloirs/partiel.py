from pathlib import Path
src=Path('translation.py').read_text()
exec(src[:src.index('from deplacer')])
route('GPIO12',6,lambda x,y,u,v:max(y,v)>81,[(97.4,81.1),(98.476,82.176),(102.78,82.176),(102.858,82.098),(106.304,82.098),(106.425,81.977),(120.773,81.977),(123.8,78.95)])
route('GPIO13',6,lambda x,y,u,v:max(y,v)>81,[(97.9,80.8),(98.993,81.893),(106.178,81.893),(106.316,81.755),(120.295,81.755),(122.9,79.15)])
route('EN_CORE',6,lambda x,y,u,v:max(y,v)>81.2,[(100.2,81),(100.79,81.59),(102.67,81.59),(102.755,81.675),(106.065,81.675),(106.207,81.533),(119.619,81.533),(120,81.152)])
route('ESP_EN',6,lambda x,y,u,v:min(x,u)>=97.55 and max(y,v)>82.3,[(97.55,82.3),(97.71,82.46),(105.27,82.46),(105.4,82.33),(106.052,82.33),(106.242,82.52)])
route('CHGLED',2,lambda x,y,u,v:x<83.5 and min(y,v)<64,[(77.75,67.6),(77.75,63.705),(77.88,63.575),(83.5,63.575)])
route('SDA',6,lambda x,y,u,v:min(x,u)>=103.65 and max(y,v)>81,[(103.65,81.3),(103.82,81.47),(105.98,81.47),(106.13,81.32),(115.38,81.32),(116.5,80.2)])
for t in tracks:
 if t.GetNetname()=='GND':
  if isinstance(t,k.PCB_VIA):
   if xy(t.GetPosition())==(78.2,63.9):t.SetPosition(pt(78.2,64.0))
  elif xy(t.GetEnd())==(78.2,63.9):
   t.SetEnd(pt(78.3,63.9))
   link=k.PCB_TRACK(b);link.SetLayer(0);link.SetNet(b.FindNet('GND'));link.SetWidth(180000);link.SetStart(pt(78.3,63.9));link.SetEnd(pt(78.2,64.0));b.Add(link);keep.append(link)
for t in removed:b.Delete(t)
b.BuildConnectivity()
save(b)
