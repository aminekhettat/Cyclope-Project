"""Étude sur copies jetables. Aucune modification du projet KiCad de référence."""
from cuivre4 import *
from controle import drc
from scenarios import table
import shutil,tempfile,json
from collections import Counter
changes={'EN_CORE':(81.6915,1,1,-1),'GPIO13':(81.902,2,-1,-1),
 'GPIO12':(82.1125,3,-1,-1),'ESP_EN':(82.323,4,-1,1)}
def adjust(b,pitch):
 for n,(y,j,left,right) in changes.items():
  dy=int(round((81.481+pitch*j-y)*1e6))
  count=0
  for t in b.GetTracks():
   if t.GetNetname()!=n or t.GetLayer()!=k.In2_Cu:continue
   for getter,setter in [(t.GetStart,t.SetStart),(t.GetEnd,t.SetEnd)]:
    q=getter()
    if q.y!=round(y*1e6):continue
    q.x+=dy*(left if q.x<105000000 else right)
    q.y+=dy
    setter(q);count+=1
  assert count==4,(n,count)
 b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones())
def zone(b):
 return {z.GetNetname():sh.union_all(list(poly(z.GetFilledPolysList(z.GetLayer())))) for z in b.Zones()}
def trial(folder,pitch):
 pcb=folder/'Cyclope.kicad_pcb'
 b=k.LoadBoard('KiCad/Cyclope.kicad_pcb')
 before=zone(b);adjust(b,pitch);after=zone(b)
 k.SaveBoard(str(pcb),b)
 diffs=[before[n].symmetric_difference(after[n]).area for n in ('GND','V33')]
 counts=[]
 for rule in ('reference','essai','1016','110'):
  src=Path('KiCad') if rule=='reference' else Path('../155-serigraphie/essai')
  for ext in ('pro','dru'):
   f=pcb.with_suffix('.kicad_'+ext)
   if (src/f.name).exists():shutil.copy(src/f.name,f)
   else:f.unlink(missing_ok=True)
  if rule in ('1016','110'):
   f.write_text(f.read_text().replace('0.10mm','0.1016mm' if rule=='1016' else '0.11mm'))
  path=folder/'essai.json'
  counts.append(sum(drc(pcb,path).values()))
  if rule=='essai' and counts[-1]:
   for v in json.loads(path.read_text())['violations'][:3]:print(pitch,v['description'],v['items'][0]['pos'],flush=True)
 return [pitch,*diffs,*counts]
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as d:
  folder=Path(d)/'pcb'
  shutil.copytree('KiCad',folder)
  results=[]
  for pitch in (.212,.213,.214,.215,.216,.22):
   results.append(trial(folder,pitch))
   print(results[-1],flush=True)
 table('Couloir','Pas_mm Delta_GND_mm2 Delta_V33_mm2 Reference Essai Test1016 Test110',results)
