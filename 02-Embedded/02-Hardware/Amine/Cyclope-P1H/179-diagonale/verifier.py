from essai179 import *
import difflib,json
def fichiers(p):return {f.relative_to(p):f.read_bytes() for f in p.rglob('*') if f.is_file() and f.name!=file}
assert fichiers(dest)==fichiers(base)
changes=[s for s in difflib.unified_diff((base/file).read_text().splitlines(),(dest/file).read_text().splitlines(),n=0) if s.startswith(('+\t','-\t'))]
assert len(changes)==12 and all(s[1:].strip().startswith(('(start ','(end ','(width ')) for s in changes)
geo=[]
for version,folder in [(164,base),(179,dest)]:
 b=load(folder)
 assert b.GetCopperLayerCount()==4 and b.GetDesignSettings().GetBoardThickness()==1000000
 z,=[p for zone in b.FindFootprintByReference('U4').Zones() for p in poly(zone.Outline())]
 f=copper(b,'AL1')[0][0]
 clip=f.intersection(sh.box(82.36,63.4,84.2,65.26))
 g=copper(b,'GND')[0][1]
 widths=[min(t.GetWidth()/1e6 for t in b.GetTracks() if t.GetNetname()=='AL1' and t.GetLayer()==l and not isinstance(t,k.PCB_VIA)) for l in [k.F_Cu,k.In2_Cu,k.B_Cu]]
 geo.append([version,*widths,clip.distance(z),clip.bounds[1]-63,clip.difference(g).area,*[clip.distance(copper(b,n)[0][0]) for n in ('DOVDD','AVDD','GND')]])
 print(geo[-1])
with open('Geometrie.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Version Min_F_mm Min_In2_mm Min_B_mm Antenne_locale_mm Bord_local_mm Hors_plan_local_mm2 DOVDD_mm AVDD_mm GND_mm'.split());w.writerows(geo)
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
charge=next(t for t in read('../167-bilan/Comparaison.csv') if t['Net']=='AL1')
rows=[]
for ver,path in [(155,'../160-sections/155-AL1.csv'),(164,'../161-bord/AL1-0.02.csv'),(178,'../178-al1/AL1-0.02.csv'),(179,'AL1-0.02.csv')]:
 r=float(read(path)[0]['R_mOhm'])
 for temp in (0,20,70):
  for section in (1,.8):
   rt=r*(1+.00393*(temp-20))/section
   rows.append([ver,temp,section,rt,rt*float(charge['Pic_A']),rt*float(charge['Eff_A'])**2])
with open('Bilan.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Version T_C Section_relative R_mOhm Pic_mV P_mW'.split());w.writerows(rows)
