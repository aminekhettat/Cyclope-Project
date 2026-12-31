"""Contrôle d’un gabarit d’encombrement uniquement, sans nomenclature de fabrication."""
import tempfile,subprocess,sys,json,shutil,csv,math
from pathlib import Path
import pcbnew as k
def pos(x,z):return k.VECTOR2I_MM(70+x,70-z)
def edge(b,x,y):
 g=k.PCB_SHAPE(b);g.SetShape(k.SHAPE_T_SEGMENT);g.SetLayer(k.Edge_Cuts)
 g.SetWidth(50000);g.SetStart(pos(*x));g.SetEnd(pos(*y));b.Add(g)
def pad(fp,n,x,z,w,h):
 p=k.PAD(fp);p.SetNumber(str(n));p.SetAttribute(k.PAD_ATTRIB_SMD)
 p.SetShape(k.PAD_SHAPE_RECT);p.SetPosition(pos(x,z));p.SetSize(k.VECTOR2I_MM(w,h))
 p.SetLayerSet(k.PAD.SMDMask());fp.Add(p)
def add(b,r,x,z):
 fp=k.FOOTPRINT(b);fp.SetReference(r);fp.SetPosition(pos(x,z))
 fp.Reference().SetVisible(False);fp.Value().SetVisible(False);b.Add(fp)
 return fp
def check(tmp,variant,offset):
 p=tmp/'essai';path=p/'P1A.kicad_pcb'
 import re
 def omit(m):
  return '' if '(layer "Edge.Cuts")' in m[0] or '(property "Reference" "U4"' in m[0] else m[0]
 body=re.sub(r'^\t\((?:footprint|gr_line)\s.*?^\t\)\n',omit,path.read_text(),flags=re.M|re.S)
 assert '(property "Reference" "U4"' not in body
 subset=p/(variant+'.kicad_pcb')
 subset.write_text(body)
 b=k.LoadBoard(str(subset))
 assert len(b.GetFootprints())==104 and not any(g.GetLayer()==k.Edge_Cuts for g in b.GetDrawings())
 corners=[(9,-12),(51,-12),(51,7),(37,7),(37,12.5),(19,12.5),(19,7),(9,7)]
 for a,c in zip(corners,corners[1:]+corners[:1]):edge(b,a,c)
 for r,x in [('D7',32.1),('D8',29.9)]:b.FindFootprintByReference(r).SetPosition(pos(x,5.15))
 ant=add(b,'ANT1',31,11.05)
 for i,(x,z) in enumerate([(29.5,10.4),(32.5,10.4),(32.5,11.7),(29.5,11.7)],1):
  pad(ant,i,x,z+offset,1,.6)
 # Enveloppe des terminaux LGA, sans extrapoler une empreinte de brasage.
 u=add(b,'U4',28,-1.5)
 for j in range(14):
  v=(j-6.5)*.4
  for i,(x,z,w,h) in enumerate([(-3.34,-v,.4,.2),(v,-3.34,.2,.4),(3.34,v,.4,.2),(-v,3.34,.2,.4)]):
   pad(u,14*i+j+1,28+x,-1.5+z,w,h)
 pad(u,57,28,-1.5,4,4)
 # Réutiliser la cellule validée en H70 pour la référence J3.
 for ref,x,z,w in [('J3',25.179762,-3.045181,.85),('ANT1',25.5,9.3,1.1),('U4',28,-6.5,.75)]:
  part=b.FindFootprintByReference(ref)
  t=part.Reference()
  t.SetLayer(k.B_SilkS if part.IsFlipped() else k.F_SilkS);t.SetMirrored(part.IsFlipped())
  t.SetTextThickness(150000);t.SetTextSize(k.VECTOR2I_MM(w,1));t.SetVisible(True)
  t.SetTextAngle(k.EDA_ANGLE(0,k.DEGREES_T));t.SetPosition(pos(x,z))
 assert b.GetCopperLayerCount()==4 and not list(b.GetTracks())
 assert len(list(u.Pads()))==57 and len(list(ant.Pads()))==4
 name=p/(variant+'.kicad_pcb')
 shutil.copyfile(path.with_suffix('.kicad_pro'),name.with_suffix('.kicad_pro'))
 k.SaveBoard(str(name),b)
 report=p/(variant+'.json')
 subprocess.run(['kicad-cli','pcb','drc','--format','json','--all-track-errors','-o',report.name,name.name],cwd=p,check=True,capture_output=True)
 d=json.loads(report.read_text())
 from collections import Counter
 results=Counter((row['severity'],row['type']) for row in d['violations'])
 print(variant,results,len(d['unconnected_items']))
 for err in d['violations']:print([g['description'] for g in err['items']])
 for (severity,key),number in sorted(results.items()):rows.append([variant,offset,severity,key,number])
 rows.append([variant,offset,'error','Non_connectés',len(d['unconnected_items'])])
 return results
rows=[]
with tempfile.TemporaryDirectory() as t:
 tmp=Path(t)
 with tempfile.TemporaryDirectory() as cwd:
  # Le témoin doit être accessible au chemin relatif utilisé par H70.
  wd=tmp/'travail'/'lot'
  wd.mkdir(parents=True)
  (tmp/'Cyclope-P1E').symlink_to(Path('../../Cyclope-P1E').resolve(),target_is_directory=True)
  subprocess.run([sys.executable,'-B',Path('../70-acces-marquage/projection.py').resolve(),tmp],cwd=wd,check=True,capture_output=True)
 bad=check(tmp,'Bord',.5)
 ok=check(tmp,'Recul',0)
 assert bad['error','copper_edge_clearance']>=2 and not sum(v for (s,key),v in ok.items() if s=='error')
with open('drc.csv','w') as stream:
 w=csv.writer(stream,delimiter=';',lineterminator='\n');w.writerow('Cas Décalage_mm Sévérité Type Nombre'.split());w.writerows(rows)
