import pcbnew as k
def retirer(b):
 ref=k.LoadBoard('../111-commandes/KiCad/Quatre/Principal.kicad_pcb')
 ids={t.m_Uuid.AsString() for t in ref.GetTracks()}
 for t in list(b.GetTracks()):
  if t.GetNetname()=='BAT_SCL' and t.m_Uuid.AsString() not in ids:b.Delete(t)
 for t in list(b.GetTracks()):
  if t.GetNetname()!='BAT_SCL':continue
  if isinstance(t,k.PCB_VIA):
   if k.ToMM(t.GetPosition()) in ((100.7,72.75),(95.7,68.95)):b.Delete(t)
  elif t.GetLayer()==k.F_Cu and 100.6<k.ToMM(t.GetStart())[0]<104.5 and k.ToMM(t.GetStart())[1]<73:b.Delete(t)
