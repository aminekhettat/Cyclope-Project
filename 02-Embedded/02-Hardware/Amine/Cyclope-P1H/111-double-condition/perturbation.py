"""Contre-exemples temporels. Le drain se relâche par défaut à t=0 si GPIO12 est perdu."""
from itertools import product
def balayage():
 for attente,largeur,etat,instant in product((8064,12919,32950,37400),(100,500,1000,5000,45000),('attente','perte12','normal','arret'),range(-2000,45001,100)):
  # RUN déjà haut. ARM38 nominal reste bas hors commande. Temps en ns.
  if etat=='attente':
   yield etat,largeur,'inhibe'
   continue
  commande=etat=='normal'
  actif=commande and 2000<=attente<47000
  distance=attente-instant
  if not actif and (-24<=distance<=24 or -24<=distance-largeur<=24):
   issue='front_proche'
  elif actif:issue='autorise'
  elif 0<distance<largeur:issue='indu'
  else:issue='inhibe'
  yield etat,largeur,issue
