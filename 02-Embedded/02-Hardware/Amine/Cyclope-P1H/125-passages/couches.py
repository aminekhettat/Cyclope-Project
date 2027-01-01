"""Restituer aussi les références héritées des couches Fab sur la face de pose."""
import pcbnew as k
file='KiCad/Cyclope.kicad_pcb'
b=k.LoadBoard(file)
for f in b.GetFootprints():
 t=f.Reference();layer=k.F_SilkS if f.GetLayer()==k.F_Cu else k.B_SilkS
 if t.GetLayer()!=layer:
  assert f.GetReference() in ('U4','J2')
  t.SetLayer(layer)
k.SaveBoard(file,b)
