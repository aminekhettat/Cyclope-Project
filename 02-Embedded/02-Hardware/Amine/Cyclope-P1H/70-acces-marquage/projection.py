"""Contrôle jetable de substitution du connecteur sans routage."""
import csv,shutil,tempfile,subprocess,sys
from pathlib import Path
import pcbnew as k
root=Path('../../Cyclope-P1E/Dossier')
def pos(x,z):return k.VECTOR2I_MM(70+x,70-z)
name='JST_ACH_BM03B-ACHSS-GAN-ETF_1x03-1MP_P1.20mm_Vertical'
mpn='BM03B-ACHSS-GAN-ETF(LF)(SN)'
def trial(t):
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
 assert data.count(' 83.5)')==4;path.write_text(data.replace(' 83.5)',' 83.45)'))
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
 board.Add(fp);fp.thisown=False
 fp.Flip(fp.GetPosition(),k.FLIP_DIRECTION_LEFT_RIGHT)
 fp.SetOrientationDegrees(-90)
 for a in fp.Pads():
  o=old[a.GetNumber()]
  a.SetNet(o.GetNet());a.SetPinFunction(o.GetPinFunction());a.SetPinType(o.GetPinType())
  print(a.GetNumber(),k.ToMM(a.GetPosition()),a.GetNetname())
 board.Remove(src)
 moves=dict(TP14=(21,-4.75),TP15=(23,-4.75),TP16=(25,-4.75),TP9=(17,-7.2),R12=(21,-6.4),R13=(23,-6.4))
 for tag,delta in [('H35',moves),('essai',dict(SW1=(46,5),SW2=(36,5),SW3=(26,5),J2=(14,-2.05))),('corrige',dict(TP9=(19,-7.6),J2=(13,-2.05),D6=(42.1,5.8),D7=(32.1,5.8),D8=(29.9,5.8)))]:
  for ref,where in delta.items():board.FindFootprintByReference(ref).SetPosition(pos(*where))
  if tag=='corrige':
   board.FindFootprintByReference('R25').SetPosition(pos(18.3,5.95))
   for g in board.GetDrawings():
    if g.GetLayer() not in (k.F_SilkS,k.B_SilkS):continue
    g.SetLayer(k.B_SilkS);g.SetMirrored(True);g.SetTextSize(k.VECTOR2I_MM(1,1))
    g.SetPosition(pos(18.3,.8) if g.GetText()=='+' else pos(16.6,-7.8))
  k.SaveBoard(str(path),board)
  cli(tag+'.rpt','pcb','drc','--schematic-parity','--all-track-errors','--severity-error')
 return path
if __name__=='__main__':
 if len(sys.argv)>1:trial(sys.argv[1])
 else:
  with tempfile.TemporaryDirectory() as t:trial(t)
