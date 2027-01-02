from base import *
b=build()
vias={'GND':((116.12,63.98403),(116.122,64.008)),'DOVDD':((114.758,63.984038),(114.783,64.008)),'VBUS':((116.145,65.497),(116.145,65.555)),'SDA':((115.263,65.497),(115.263,65.555))}
shifts={
 'BAT':{(114.341566,64.868068):(114.395498,64.922),(116.401566,64.868068):(116.401566,64.922),(116.551566,64.868068):(116.57,64.922),(116.672566,64.747068):(116.744932,64.747068)},
 'TS':{(114.549099,64.403048):(114.600051,64.454),(116.322051,64.403048):(116.36,64.454),(116.476,64.249099):(116.564901,64.249099)},
 'IRQ':{(114.59,64.41):(114.64,64.46),(114.69,64.41):(114.74,64.46),(115.335,65.055):(115.335,65.055)}}
for t in b.GetTracks():
 n=t.GetNetname()
 if isinstance(t,k.PCB_VIA):
  if n in vias and xy(t.GetPosition())==vias[n][0]:
   t.SetPosition(pt(*vias[n][1]));t.SetWidth(450000);print(n)
  continue
 if n in shifts:
  for a,write in [(xy(t.GetStart()),t.SetStart),(xy(t.GetEnd()),t.SetEnd)]:
   if a in shifts[n]:write(pt(*shifts[n][a]))
b.FindFootprintByReference('C26').Move(pt(-.045,0))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H312')
b.BuildConnectivity();save(b)
