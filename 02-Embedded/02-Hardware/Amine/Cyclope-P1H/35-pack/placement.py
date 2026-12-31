"""Contrôle jetable de substitution du connecteur sans routage."""
import csv,shutil,tempfile,subprocess,sys
from pathlib import Path
import pcbnew as k
root=Path('../../Cyclope-P1E/Dossier')
def pos(x,z):return k.VECTOR2I_MM(70+x,70-z)
name='JST_ACH_BM03B-ACHSS-GAN-ETF_1x03-1MP_P1.20mm_Vertical'
mpn='BM03B-ACHSS-GAN-ETF(LF)(SN)'
with tempfile.TemporaryDirectory() as t:
 p=Path(t)/'essai'
 shutil.copytree(root,p)
 def cli(rep,*a):
  r=subprocess.run(['kicad-cli',*a,'-o',rep,'P1A.kicad_'+('sch' if a[0]=='sch' else 'pcb')],cwd=p,check=True,capture_output=True,text=True)
  print(r.stdout.rstrip())
  shutil.copyfile(p/rep,rep)
 path=p/'P1A.kicad_pcb'
 import re
 data,n=re.subn(r'^\t\((?:segment|via|zone)\n.*?^\t\)\n','',path.read_text(),flags=re.S|re.M)
 assert n==1488,n
 path.write_text(data)
 board=k.LoadBoard(str(path))
 assert board.GetCopperLayerCount()==4
 assert not list(board.GetTracks())
 mod=Path('/usr/share/kicad/footprints/Connector_JST.pretty/'+name+'.kicad_mod').read_text()
 mod=mod.replace(name,'ACH3_H35',1).replace('(pad "MP"','(pad "M2"',1)
 (p/'P1A.pretty/ACH3_H35.kicad_mod').write_text(mod)
 sch=p/'F02.kicad_sch'
 sch.write_text(sch.read_text().replace('PH3_P1C','ACH3_H35').replace('B3B-PH-SM4-TB(LF)(SN)',mpn))
 cli('erc.rpt','sch','erc','--severity-error')
 src=board.FindFootprintByReference('J3')
 old={a.GetNumber():a for a in src.Pads()}
 fp=k.FootprintLoad(str(p/'P1A.pretty'),'ACH3_H35')
 fp.SetFPID(k.LIB_ID('P1A','ACH3_H35'))
 fp.SetReference('J3');fp.SetValue(mpn);fp.SetPath(src.GetPath())
 fp.SetPosition(pos(22,-.4))
 board.Add(fp)
 fp.Flip(fp.GetPosition(),k.FLIP_DIRECTION_LEFT_RIGHT)
 fp.SetOrientationDegrees(-90)
 for a in fp.Pads():
  o=old[a.GetNumber()]
  a.SetNet(o.GetNet());a.SetPinFunction(o.GetPinFunction());a.SetPinType(o.GetPinType())
  print(a.GetNumber(),k.ToMM(a.GetPosition()),a.GetNetname())
 board.Remove(src)
 for tag,moves in [('initial',{}),('final',dict(TP14=(21,-4.75),TP15=(23,-4.75),TP16=(25,-4.75),TP9=(17,-7.2),R12=(21,-6.4),R13=(23,-6.4)))]:
  for ref,where in moves.items():board.FindFootprintByReference(ref).SetPosition(pos(*where))
  k.SaveBoard(str(path),board)
  cli(tag+'.rpt','pcb','drc','--schematic-parity','--all-track-errors','--severity-error')

 assert '** Found 0 DRC violations **' in Path('final.rpt').read_text()
 assert '** Found 0 Footprint errors **' in Path('final.rpt').read_text()
 assert abs(k.ToMM(fp.FindPadByNumber('1').GetPosition())[0]-90.125)<.001
 with open('obstacles.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n')
  w.writerow(['Ref','MPN_ou_valeur','Xmin','Xmax','Zmin','Zmax','hauteur_etude'])
  for item in sorted(board.GetFootprints(),key=lambda i:i.GetReference()):
   ref=item.GetReference()
   if item.GetLayer()!=k.B_Cu or ref=='J3':continue
   rect=item.GetBoundingBox(False,False)
   h=0.1 if ref.startswith('TP') else 2.7 if ref.startswith('J') else 2 if ref.startswith('SW') else 1.5 if ref in ['C3','C4'] else 1.1 if ref[0] in 'CU' else .65
   w.writerow([ref,item.GetValue(),*[round(v,5) for v in [rect.GetLeft()/1e6-70,rect.GetRight()/1e6-70,70-rect.GetBottom()/1e6,70-rect.GetTop()/1e6]],h])
