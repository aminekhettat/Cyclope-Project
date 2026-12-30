def masses(k,b):
 for layer in (k.F_Cu,k.B_Cu):
  z=k.ZONE(b);z.SetLayer(layer);z.SetNet(b.FindNet('GND'))
  z.SetLocalClearance(200000);z.SetMinThickness(200000);z.SetPadConnection(k.ZONE_CONNECTION_FULL)
  z.SetIslandRemovalMode(k.ISLAND_REMOVAL_MODE_ALWAYS)
  contour=k.SHAPE_LINE_CHAIN()
  for x,y in [(79,63),(121,63),(121,81.72),(108,81.72),(107.72,82),(107,82),(107,83.5),(89,83.5),(89,82),(79,82)]:contour.Append(k.VECTOR2I_MM(x,y))
  contour.SetClosed(True);z.AddPolygon(contour);b.Add(z)
