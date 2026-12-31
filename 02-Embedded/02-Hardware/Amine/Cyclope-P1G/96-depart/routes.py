deleted=[ref('R301')]
par=deleted[0]
fp=k.FootprintLoad('/usr/share/kicad/footprints/Resistor_SMD.pretty','R_0201_0603Metric');fp.SetFPID(k.LIB_ID('Resistor_SMD','R_0201_0603Metric'))
b.Add(fp);fp.SetReference('R301');fp.SetValue('1k5');fp.SetPath(par.GetPath());fp.SetSheetfile(par.GetSheetfile());fp.SetSheetname(par.GetSheetname())
fp.SetPosition(xy(109.39,65.41));fp.SetOrientationDegrees(90);fp.Reference().SetVisible(False);fp.Value().SetVisible(False)
for pad in fp.Pads():
 if pad.GetNumber():pad.SetNet(nets['V33' if pad.GetNumber()=='1' else 'OE_N'])
b.Remove(par)
for t in list(b.GetTracks()):
 a=pt(t.GetStart());n=t.GetNetname().split('/')[-1]
 if n=='GND' and a==(108.1,64.35) and t.GetLayer()==2:deleted.append(t);b.Remove(t);continue
 if (n=='V33' and a in [(109.3,63.85),(109.3,64.),(109.8,64.5),(109.8,65.25)]) or (n=='BTN3' and a in [(106.5,63.75),(106.9,64.15),(106.5,63.65),(107.65,65.3),(108.55,65.3),(107.55,65.2),(109.2,64.65),(107.55,64.8)]) or (n=='OE_N' and a in [(109.3,64.85),(108.95,65.2)]):
  deleted.append(t);b.Remove(t);continue
 for loc,move in [(t.GetStart,t.SetStart),(t.GetEnd,t.SetEnd)]:
  if pt(loc())==(108.1,64.) and isinstance(t,k.PCB_VIA):move(xy(107.84,64.27))
via('BTN3',109.34,64.51)
route('BTN3',6,.1,[(109.34,64.51),(109.05,64.8),(106.60,64.8),(106.5,64.9)])
route('V33',0,.1,[(109.39,65.73),(109.32,65.80),(109.25,65.80)])
route('OE_N',0,.1,[(109.39,65.09),(109.28,65.2),(107.7,65.2)])
route('SYS_V',0,.10,[(108.16,63.875),(108.085,63.8),(104.55,63.8),(104.45,63.9)])
route('SYS',0,.12,[(108.66,63.875),(109.685,63.875),(109.72,63.84)])
route('SYS',0,.1,[(108.66,63.875),(108.94,64.155),(108.94,64.595),(108.66,64.875)])
route('SYS',0,.10,[(103.3,63.9),(103.63,63.57),(108.355,63.57),(108.66,63.875)])
route('GND',0,.12,[(108.16,64.375),(107.945,64.375),(107.84,64.27)])
route('GND',0,.16,[(110.68,63.84),(110.68,64.77),(110.76,64.85)])
route('BTN3',2,.10,[(106.9,64.14),(107.55,64.79),(107.55,65.2),(107.65,65.3),(108.55,65.3),(109.34,64.51)])
for t in list(b.GetTracks()):
 if t.GetNetname()=='PB' and t.GetLayer()==12 and pt(t.GetStart())==(111.55,64.65):
  deleted.append(t);b.Remove(t)
  route('PB',12,.1,[(111.55,64.65),(110.55,64.65),(110.3,64.9),(108.8,64.9),(108.55,64.65),(105.85,64.65)])
route('GND',2,.16,[(108.1,64.35),(108.02,64.27),(107.84,64.27)])
