"""Grammes. Les plafonds alloués restent à faire garantir par les fournisseurs."""
from parametres import *
from math import ceil
assert lirecsv('Cyclope-P1')==lirecsv('Integration')
mesh=lirecsv('Integration')
def vol(*labels):return sum(float(r['Volume_mm3']) for r in mesh if r['Groupe'] in labels)
clip=vol('Pince')
shell=vol('Flanc','Face','Fond','Chant','Talon','Cadre')
print('mm3 pince coque alu',clip,shell,vol('Diffuseur','Retour aluminium'))
assert abs(clip-1044)<.02 and abs(vol('Diffuseur','Retour aluminium')-300)<.02
def coque(x,z,y,t):
 return x*y*z-(x-2*t)*(y-2*t)*(z-2*t)
assert abs(coque(100,29,16,1)-12*14-9*9-shell)<.1
def pcb(A,x,w):
 # Tolérance d'usinage +0,2 mm par bord. Pas de crédit pour les perçages.
 surface=A+(.4*(x+20.45)+.16 if w else 0)
 ep,cu,rho,fin=(1.1,.12,1.95,.15) if w else (1,.105*.65,1.85,.07)
 return surface*((ep-cu)*rho+cu*8.96)/1000+fin
def compose(v,pl):
 name,L,H,E,A=v;n,l,h,t,a=pl
 length={'H70':42,'X0':46}.get(name,L-54)
 def b(nom,ma):return nom,ma
 return {
 'Pack protégé avec sonde hors faisceau':b(24,27),
 'Faisceau serti et fiche mobile':b(.42,.65),
 'Caméra avec optique et nappe':b(1.6,2.4),
 'PCB nu quatre couches':b(pcb(A,length,False),pcb(A,length,True)),
 'WROOM':b(2.148,2.4),
 'J1 J2 J3 et boutons sur PCB':b(1.1,1.55),
 'Autres composants et brasure':b(.85,1.35),
 'Coque PA12':b((coque(L,H,E,1)-12*(E-2)-81)*.00093,coque(L+.2,H+.2,E+.2,1.1)*.001),
 'Pince avec ressort et axe':b(clip*.00093+.25,clip*1.12*.001+.50),
 'Fixations et maintien interne':b(.45,.8),
 'Joints membranes guides optiques':b(.55,.95),
 'Colles finition et étiquettes':b(.20,.40),
 'Plaque avec retour':b(metal(pl,E),metal(pl,E,True)),
 'Interface isolante':b(a*1*2.4/1000,a*1.35*3/1000),
 'Pâte thermique':b(a*.1*2.5/1000,a*.15*3.2/1000)}
detail=[];summary=[]
for v in variants:
 for pl in plates:
  items=compose(v,pl)
  for key,(a,b) in items.items():
   assert b>=a>=0
   detail.append(dict(version=v[0],plaque=pl[0],poste=key,nom_g=round(a,5),plus_g=round(b-a,5),max_modele_g=round(b,5)))
  nom,ma=map(sum,zip(*items.values()))
  sub=sum(items[k][1] for k in list(items)[3:7])
  summary.append(dict(version=v[0],plaque=pl[0],nom_g=round(nom,4),max_modele_g=round(ma,4),cumul_plus_g=round(ma-nom,4),marge_nom_g=round(50-nom,4),marge_max_g=round(49.9-ma,4),pack_admissible_g=round(49.9-ma+27,4),pcba_max_g=round(sub,4),thermique_max_g=round(sum(x[1] for x in list(items.values())[-3:]),4)))
export('postes',detail);export('bilan',summary)
assert len(detail)==525 and len(summary)==35
