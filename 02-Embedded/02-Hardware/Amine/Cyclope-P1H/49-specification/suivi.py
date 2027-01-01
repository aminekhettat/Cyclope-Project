"""Rattacher les essais de révision aux exigences sans modifier les registres historiques."""
import csv
from pathlib import Path
src=Path('..')
def rows(p):
 with open(p,encoding='utf-8-sig',newline='') as f:return list(csv.reader(f,delimiter=';'))
mapping={
 'H151':('151-passage','exigences.md','Passage.csv','PassageH150.rpt','PassageH151.rpt','Distribution.csv','Resistance.csv','Temporisation.csv','clkH149.cir','clkH149.log','SeuilPlan.csv','BOM.csv','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Plans.csv','Jeux.csv','Commandes.csv','Liaisons.csv','TrajetsRUN.csv','Horloge.csv','armnH147.log','armnH147.cir','PWROK.csv','Flottant.csv','pwrokH146.log','flottantH146.log','pwrokH146.cir','flottantH146.cir','AccesTP.csv','Retours.csv','Branche.csv','armH144.log','armH144.cir','TransitoiresARM.csv','armH143.log','armH143.cir','TransitoiresMR.csv','clrH142.log','clrH142.cir','Proximite.csv','Voisinage.csv','Pont.csv','ViasV33.csv','Video.csv','Camera.csv','Percages.csv','Evolution.csv','Obstacles.csv','Reperes.csv','Plan.html','AMDEC.csv','Charge.csv','SCCB.csv','sccbH138.cir','sccbH138.log'),
 'H150':('150-v33','exigences.md','Distribution.csv','Resistance.csv','Temporisation.csv','clkH149.cir','clkH149.log','SeuilPlan.csv','BOM.csv','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Plans.csv','Jeux.csv','Commandes.csv','Liaisons.csv','TrajetsRUN.csv','Horloge.csv','armnH147.log','armnH147.cir','PWROK.csv','Flottant.csv','pwrokH146.log','flottantH146.log','pwrokH146.cir','flottantH146.cir','AccesTP.csv','Retours.csv','Branche.csv','armH144.log','armH144.cir','TransitoiresARM.csv','armH143.log','armH143.cir','TransitoiresMR.csv','clrH142.log','clrH142.cir','Proximite.csv','Voisinage.csv','Pont.csv','ViasV33.csv','Video.csv','Camera.csv','Percages.csv','Evolution.csv','Obstacles.csv','Reperes.csv','Plan.html','AMDEC.csv','Charge.csv','SCCB.csv','sccbH138.cir','sccbH138.log'),
 'H149':('149-rc','exigences.md','Temporisation.csv','clkH149.cir','clkH149.log','SeuilPlan.csv','BOM.csv','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Plans.csv','Jeux.csv','Commandes.csv','Liaisons.csv','TrajetsRUN.csv','Horloge.csv','armnH147.log','armnH147.cir','PWROK.csv','Flottant.csv','pwrokH146.log','flottantH146.log','pwrokH146.cir','flottantH146.cir','AccesTP.csv','Retours.csv','Branche.csv','armH144.log','armH144.cir','TransitoiresARM.csv','armH143.log','armH143.cir','TransitoiresMR.csv','clrH142.log','clrH142.cir','Proximite.csv','Voisinage.csv','Pont.csv','ViasV33.csv','Video.csv','Camera.csv','Percages.csv','Evolution.csv','Obstacles.csv','Reperes.csv','Plan.html','AMDEC.csv','Charge.csv','SCCB.csv','sccbH138.cir','sccbH138.log'),
 'H148':('148-clk2','exigences.md','BOM.csv','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Plans.csv','Jeux.csv','Commandes.csv','Liaisons.csv','TrajetsRUN.csv','Horloge.csv','armnH147.log','armnH147.cir','PWROK.csv','Flottant.csv','pwrokH146.log','flottantH146.log','pwrokH146.cir','flottantH146.cir','AccesTP.csv','Retours.csv','Branche.csv','armH144.log','armH144.cir','TransitoiresARM.csv','armH143.log','armH143.cir','TransitoiresMR.csv','clrH142.log','clrH142.cir','Proximite.csv','Voisinage.csv','Pont.csv','ViasV33.csv','Video.csv','Camera.csv','Percages.csv','Evolution.csv','Obstacles.csv','Reperes.csv','Plan.html','AMDEC.csv','Charge.csv','SCCB.csv','sccbH138.cir','sccbH138.log'),
 'H147':('147-armn','exigences.md','BOM.csv','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Plans.csv','Jeux.csv','Commandes.csv','Liaisons.csv','TrajetsRUN.csv','Horloge.csv','armnH147.log','armnH147.cir','PWROK.csv','Flottant.csv','pwrokH146.log','flottantH146.log','pwrokH146.cir','flottantH146.cir','AccesTP.csv','Retours.csv','Branche.csv','armH144.log','armH144.cir','TransitoiresARM.csv','armH143.log','armH143.cir','TransitoiresMR.csv','clrH142.log','clrH142.cir','Proximite.csv','Voisinage.csv','Pont.csv','ViasV33.csv','Video.csv','Camera.csv','Percages.csv','Evolution.csv','Obstacles.csv','Reperes.csv','Plan.html','AMDEC.csv','Charge.csv','SCCB.csv','sccbH138.cir','sccbH138.log'),
 'H146':('146-pwrok','exigences.md','BOM.csv','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Plans.csv','Jeux.csv','Commandes.csv','Liaisons.csv','TrajetsRUN.csv','PWROK.csv','Flottant.csv','pwrokH146.log','flottantH146.log','pwrokH146.cir','flottantH146.cir','AccesTP.csv','Retours.csv','Branche.csv','armH144.log','armH144.cir','TransitoiresARM.csv','armH143.log','armH143.cir','TransitoiresMR.csv','clrH142.log','clrH142.cir','Proximite.csv','Voisinage.csv','Pont.csv','ViasV33.csv','Video.csv','Camera.csv','Percages.csv','Evolution.csv','Obstacles.csv','Reperes.csv','Plan.html','AMDEC.csv','Charge.csv','SCCB.csv','sccbH138.cir','sccbH138.log'),
 'H145':('145-charge','exigences.md','BOM.csv','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Plans.csv','Jeux.csv','Commandes.csv','Liaisons.csv','TrajetsRUN.csv','AccesTP.csv','Retours.csv','Branche.csv','armH144.log','armH144.cir','TransitoiresARM.csv','armH143.log','armH143.cir','TransitoiresMR.csv','clrH142.log','clrH142.cir','Proximite.csv','Voisinage.csv','Pont.csv','ViasV33.csv','Video.csv','Camera.csv','Percages.csv','Evolution.csv','Obstacles.csv','Reperes.csv','Plan.html','AMDEC.csv','Charge.csv','SCCB.csv','sccbH138.cir','sccbH138.log'),
 'H144':('144-r112','exigences.md','BOM.csv','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Plans.csv','Jeux.csv','Commandes.csv','Liaisons.csv','TrajetsRUN.csv','Retours.csv','Branche.csv','armH144.log','armH144.cir','TransitoiresARM.csv','armH143.log','armH143.cir','TransitoiresMR.csv','clrH142.log','clrH142.cir','Proximite.csv','Voisinage.csv','Pont.csv','ViasV33.csv','Video.csv','Camera.csv','Percages.csv','Evolution.csv','Obstacles.csv','Reperes.csv','Plan.html','AMDEC.csv','Charge.csv','SCCB.csv','sccbH138.cir','sccbH138.log'),
 'H143':('143-arm','exigences.md','BOM.csv','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Plans.csv','Jeux.csv','Commandes.csv','Liaisons.csv','TrajetsRUN.csv','TransitoiresARM.csv','armH143.log','armH143.cir','TransitoiresMR.csv','clrH142.log','clrH142.cir','Proximite.csv','Voisinage.csv','Pont.csv','ViasV33.csv','Video.csv','Camera.csv','Percages.csv','Evolution.csv','Obstacles.csv','Reperes.csv','Plan.html','AMDEC.csv','Charge.csv','SCCB.csv','sccbH138.cir','sccbH138.log'),
 'H142':('142-clr2','exigences.md','BOM.csv','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Plans.csv','Jeux.csv','Commandes.csv','Liaisons.csv','TrajetsRUN.csv','TransitoiresMR.csv','clrH142.log','clrH142.cir','Proximite.csv','Voisinage.csv','Pont.csv','ViasV33.csv','Video.csv','Camera.csv','Percages.csv','Evolution.csv','Obstacles.csv','Reperes.csv','Plan.html','AMDEC.csv','Charge.csv','SCCB.csv','sccbH138.cir','sccbH138.log'),
 'H141':('141-run','exigences.md','BOM.csv','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Plans.csv','Jeux.csv','Commandes.csv','Liaisons.csv','TrajetsRUN.csv','Proximite.csv','Voisinage.csv','Pont.csv','ViasV33.csv','Video.csv','Camera.csv','Percages.csv','Evolution.csv','Obstacles.csv','Reperes.csv','Plan.html','AMDEC.csv','Charge.csv','SCCB.csv','sccbH138.cir','sccbH138.log'),
 'H140':('140-gpio12','exigences.md','BOM.csv','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Plans.csv','Jeux.csv','Commandes.csv','Liaisons.csv','Proximite.csv','Voisinage.csv','Pont.csv','ViasV33.csv','Video.csv','Camera.csv','Percages.csv','Evolution.csv','Obstacles.csv','Reperes.csv','Plan.html','AMDEC.csv','Charge.csv','SCCB.csv','sccbH138.cir','sccbH138.log'),
 'H139':('139-gpio13','exigences.md','BOM.csv','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Plans.csv','Jeux.csv','Commandes.csv','Voisinage.csv','Pont.csv','ViasV33.csv','Video.csv','Camera.csv','Percages.csv','Evolution.csv','Obstacles.csv','Reperes.csv','Plan.html','AMDEC.csv','Charge.csv','SCCB.csv','sccbH138.cir','sccbH138.log'),
 'H138':('138-sccb','exigences.md','BOM.csv','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Plans.csv','Jeux.csv','Commandes.csv','Voisinage.csv','Pont.csv','ViasV33.csv','Video.csv','Camera.csv','Percages.csv','Evolution.csv','Obstacles.csv','Reperes.csv','Plan.html','AMDEC.csv','Charge.csv','SCCB.csv','sccbH138.cir','sccbH138.log'),
 'H137':('137-veille','exigences.md','BOM.csv','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Plans.csv','Jeux.csv','Commandes.csv','Voisinage.csv','Pont.csv','ViasV33.csv','Video.csv','Camera.csv','Percages.csv','Evolution.csv','Obstacles.csv','Reperes.csv','Plan.html','AMDEC.csv','Veille.csv','pwdnH137.cir','pwdnH137.log'),
 'H136':('136-pwdn','exigences.md','BOM.csv','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Plans.csv','Jeux.csv','Commandes.csv','Voisinage.csv','Pont.csv','ViasV33.csv','Video.csv','Camera.csv','Percages.csv','Evolution.csv','Obstacles.csv','Reperes.csv','Plan.html','AMDEC.csv','DVDD.csv'),
 'H135':('135-reset','exigences.md','BOM.csv','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Plans.csv','Jeux.csv','Commandes.csv','Voisinage.csv','Pont.csv','ViasV33.csv','Video.csv','Camera.csv','Percages.csv','Evolution.csv','Obstacles.csv','Reperes.csv','Plan.html','AMDEC.csv','Reset.csv','resetH135.cir','resetH135.log'),
 'H134':('134-enio','exigences.md','BOM.csv','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Plans.csv','Jeux.csv','Commandes.csv','Voisinage.csv','Pont.csv','ViasV33.csv','Video.csv','Camera.csv','Percages.csv','Evolution.csv','Obstacles.csv','Reperes.csv','Plan.html','AMDEC.csv'),
 'H133':('133-ena','exigences.md','BOM.csv','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Plans.csv','Jeux.csv','Commandes.csv','Voisinage.csv','Couplage.csv','couplageH133.cir','couplageH133.log','Video.csv','Camera.csv','Percages.csv','Evolution.csv','Obstacles.csv','Reperes.csv','Plan.html','AMDEC.csv'),
 'H132':('132-reqa','exigences.md','BOM.csv','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Plans.csv','Jeux.csv','Commandes.csv','Voisinage.csv','ViasV33.csv','Camera.csv','Percages.csv','Evolution.csv','Obstacles.csv','Reperes.csv','Plan.html','AMDEC.csv'),
 'H131':('131-core','exigences.md','BOM.csv','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Plans.csv','Jeux.csv','Commandes.csv','ViasV33.csv','Camera.csv','Percages.csv','Evolution.csv','Obstacles.csv','Reperes.csv','Plan.html','AMDEC.csv'),
 'H130':('130-al2','exigences.md','BOM.csv','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Plans.csv','Jeux.csv','AL2.csv','MesureAL2.csv','Camera.csv','Percages.csv','Evolution.csv','Obstacles.csv','Reperes.csv','Plan.html','AMDEC.csv'),
 'H129':('129-rails','exigences.md','BOM.csv','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Plans.csv','Jeux.csv','AL1.csv','Mesure.csv','Percages.csv','Evolution.csv','Obstacles.csv','Reperes.csv','Plan.html','AMDEC.csv'),
 'H128':('128-sda','exigences.md','BOM.csv','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Plans.csv','Jeux.csv','Bus.csv','busH128.cir','busH128.log','Evolution.csv','Obstacles.csv','Reperes.csv','Plan.html','AMDEC.csv'),
 'H127':('127-axp','exigences.md','BOM.csv','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Plans.csv','Jeux.csv','DOVDD.csv','Evolution.csv','Obstacles.csv','Reperes.csv','Plan.html','AMDEC.csv'),
 'H126':('126-camera','exigences.md','BOM.csv','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Plans.csv','Jeux.csv','Evolution.csv','Reperes.csv','Plan.html','AMDEC.csv'),
 'H125':('125-passages','exigences.md','BOM.csv','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Plans.csv','Jeux.csv','Evolution.csv','Reperes.csv','Plan.html','AMDEC.csv'),
 'H124':('124-commandes','exigences.md','BOM.csv','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Plans.csv','Jeux.csv','Evolution.csv','Obstacles.csv','AMDEC.csv'),
 'H123':('123-departs','exigences.md','BOM.csv','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Plans.csv','Jeux.csv','Video.csv','Puissance.csv','AMDEC.csv'),
 'H122':('122-couloirs','exigences.md','BOM.csv','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Plans.csv','Jeux.csv','Proximite.csv','AMDEC.csv'),
 'H121':('121-monocarte','exigences.md','BOM.csv','Schema.pdf','erc.rpt','drc.rpt','KiCad/Cyclope.kicad_pcb','Ouverts.csv','Montage.blend','Jeux.csv','Masse.csv','AMDEC.csv'),
 'H119':('119-butee','exigences.md','Plage.blend','plage.rpt','solution.rpt','verification.txt','jeux_plage.csv','plage.csv','chaine.csv','AMDEC.csv'),
 'H118':('118-contour','exigences.md','Axe.blend','axe14.rpt','erc.rpt','verification.txt','Integration.csv','Cyclope-P1.csv','Acces.csv','kicad.txt','AMDEC.csv'),
 'H117':('117-module','exigences.md','Rangs.blend','pastilles.csv','ordre.csv','axes.txt','comparatif.csv','releve.csv','verification.txt','AMDEC.csv'),
 'H116':('116-retour-j2','exigences.md','j2.csv','kicad.txt','nappeH116.log','coupleH116.log','ecarts.csv','verification.txt','sensibilite.csv','sensibilite_tem.csv','AMDEC.csv'),
 'H115':('115-motifs','exigences.md','bornes.csv','tri.csv','motifsH115.log','comparaison.txt','ecarts.csv','verification.txt','mesures.csv','essais.txt','AMDEC.csv'),
 'H114':('114-synchro','exigences.md','synchroH114.log','rebondH114.log','cas.csv','verification.txt','ecarts.csv','rebond.csv','fronts.txt','AMDEC.csv'),
 'H113':('113-temporisation','exigences.md','directH113.log','inverseH113.log','cibleH113.log','brochesH113.log','alimH113.log','temoinH113.log','verification.txt','essais.txt','kicad.txt','comparaison.txt','AMDEC.csv'),
 'H112':('112-duree-confirmation','exigences.md','dureeH112.log','dechargeH112.log','chuteH112.log','longH112.log','cycleH112.log','railH112.log','verification.txt','essais.txt','kicad.txt','AMDEC.csv'),
 'H111':('111-double-condition','exigences.md','armH111.log','conditionH111.log','repriseH111.log','arm.csv','condition.csv','reprise.csv','fenetre.csv','perturbation.csv','verification.txt','essais.txt','kicad.txt','AMDEC.csv'),
 'H110':('110-effacement-gpio12','exigences.md','armH110.log','sortieH110.log','priseH110.log','xclkH110.log','sequences.csv','prise.csv','xclk.csv','verification.txt','essais.txt','kicad.txt','AMDEC.csv'),
 'H109':('109-reset-local','exigences.md','localH109.log','phaseH109.log','filtreH109.log','local.csv','ordre.csv','filtre.csv','verification.txt','kicad.txt','AMDEC.csv'),
 'H108':('108-comparaison-rails','exigences.md','sccbH108.log','perteH108.log','veilleH108.log','injection.csv','demarrage.csv','sccb.csv','verification.txt','kicad.txt','AMDEC.csv'),
 'H107':('107-isolation-commandes','exigences.md','sccbH107.log','isoH107.log','resetH107.log','injection.csv','repos.csv','sccb.csv','verification.txt','kicad.txt','AMDEC.csv'),
 'H106':('106-effacement','exigences.md','coeurH106.log','v33H106.log','coeur.csv','injection.csv','reset.csv','passages.csv','delais.csv','catalogue.csv','budget.csv','erc.rpt','drc.rpt','drc-020.rpt','AMDEC.csv'),
 'H105':('105-autorisation-video','exigences.md','oeH105.log','pertesH105.log','arbitreH105.log','delais.csv','defauts.csv','autorite.csv','coupure.hpp','essais.txt','AMDEC.csv'),
 'H104':('104-octet','exigences.md','octetH104.log','cas.csv','ecarts.csv','bilan.csv','budget.csv','catalogue.csv','nomenclature.csv','erc.rpt','drc.rpt','drc-020.rpt','AMDEC.csv'),
 'H103':('103-extremes-video','exigences.md','chargeH103.log','cas.csv','ecarts.csv','bilan.csv','tensions.csv','AMDEC.csv'),
 'H102':('102-retour-commun','exigences.md','communH102.log','finH102.log','bilan.csv','fronts.csv','fin.csv','ecarts.csv','sensibilite.csv','cadence.csv','reception.csv','AMDEC.csv'),
 'H101':('101-croisement','exigences.md','coin0H101.cir','coin2H101.cir','controle.py','reference.csv','coin0H101.log','coin0H101.csv','coin2H101.log','coin2H101.csv','comparaison.csv','AMDEC.csv'),
 'H100':('100-pont','exigences.md','pontH100.cir','pontH100.log','rejeu.csv','bilan.csv','catalogue.csv','AMDEC.csv'),
 'H99':('99-pointe-haute','exigences.md','trace.txt','formes.csv','ng.csv','nappe.csv','marges.csv','limites.csv','comparaison.csv','../94-capture/gearH94.log','AMDEC.csv'),
 'H98':('98-commutateurs','exigences.md','inverseH98.log','departH98.log','sequenceH98.log','ctseqH98.log','ctdepH98.log','inverse.csv','depart.csv','sequence.csv','ct.csv','budget.csv','catalogue.csv','drc.rpt','drc-020.rpt','erc.rpt','AMDEC.csv'),
 'H97':('97-pointe','exigences.md','trace.txt','formes.csv','ng.csv','nappe.csv','marges.csv','comparaison.csv','limiteH97.log','localH97.log','resistance.csv','local.csv','AMDEC.csv'),
 'H96':('96-inhibition','exigences.md','ensembleH96.log','injectionH96.log','reprise.csv','temps.csv','injection.csv','catalogue.csv','budget.csv','AMDEC.csv'),
 'H95':('95-video','exigences.md','horlogeH95.log','retourH95.log','arret.csv','fuites.csv','temps.csv','puissance.csv','catalogue.csv','budget.csv','erc.rpt','drc.rpt','drc-020.rpt','broches.csv','AMDEC.csv'),
 'H94':('94-capture','exigences.md','front400.csv','sensibilite.csv','precision.csv','nappe.csv','ng.csv','catalogue.csv','verification.txt','banc.md','AMDEC.csv'),
 'H93':('93-commandes','exigences.md','odH93.log','retours.csv','commandes.c','essais.txt','AMDEC.csv'),
 'H92':('92-horloges','exigences.md','audit.txt','profils.csv','clkH92.log','fronts.csv','xclk_s3.c','cible.h','essais.txt','AMDEC.csv'),
 'H91':('91-force','exigences.md','table.txt','sccbH91.log','finH91.log','bilan.csv','bilan-fin.csv','force.h','essais.txt','reception.csv','AMDEC.csv'),
 'H90':('90-repos','exigences.md','reposH90.log','rappelH90.log','disparition.csv','rappels.csv','ecarts.csv','ov3660_repos.hpp','pilote.txt','rappel_s3.cpp','bilan.txt','AMDEC.csv'),
 'H89':('89-maintien','exigences.md','avchH89.log','driveH89.log','defautH89.log','reseauxH89.log','defaut.csv','bilan.csv','synthese.csv','budget.csv','drc-reseau.csv','AMDEC.csv'),
 'H88':('88-commutation','exigences.md','busH88.log','isoH88.log','odH88.log','commandes.csv','bilan.csv','retours.csv','drc.csv','kicad.csv','AMDEC.csv'),
 'H87':('87-retours','exigences.md','perteH87.log','frontH87.log','fenetre.csv','dynamique.csv','verification.csv','front.csv','decharge.csv','AMDEC.csv'),
 'H86':('86-adaptation','exigences.md','broches.csv','avcH86.log','driveH86.log','courbes.csv','source.csv','timing.csv','puissance.csv','drc.csv','AMDEC.csv'),
 'H85':('85-ov3660','exigences.md','pistes.csv','interface.csv','video.csv','od.csv','niveaux.csv','timing.csv','railsH85.log','panneH85.log','retourH85.log','kicad.csv','reception.csv'),
 'H84':('84-vbus-axp','marges.csv','plafonds.csv','partage.csv','margeH84.log','axp_observation.hpp','bilan.txt','reception.csv','kicad.csv'),
 'H83':('83-ovp','plages.csv','rapide.csv','defauts.csv','maintien.csv','fenetreH83.log','froidH83.log','rapideH83.log','kicad.csv'),
 'H82':('82-entree','bilan.csv','tri.csv','lt.csv','ecarts.csv','coins.csv','kicad.csv','zone.csv','essais.csv'),
 'H81':('81-prise','jeux.csv','Prise.blend','exigences.md'),
 'H80':('80-reprise','usb.csv','kicad.csv','bilan.csv','chocs.csv','pannes.csv','limites.csv','retrait.csv','essais.csv'),
 'H79':('79-vbus','protections.csv','statique.csv','mixte.csv','variantes.csv','parite.csv','Presence.pdf','erc.rpt','drc.rpt','drc-020.rpt'),
 'H78':('78-autonomie','images.csv','mesures.csv','budget.csv','jeux.csv','masses.csv','contrat_parois.csv','Pack102540.blend','terrain.csv'),
 'H77':('77-acces','faces.csv','rotation.csv','passages.csv','masses.csv','Acces.blend','essais.csv'),
 'H76':('76-axp','profil.md','pins.csv','kicad.csv','diagnostics.csv','seuils.csv','placement.csv','sensibilite.csv','procheH76.csv'),
 'H75':('75-pcba','budget.csv','catalogue.csv','pochoir.csv','flexion.csv','couplage.csv','jeu.csv','kicad.csv','X55-appui.blend'),
 'H74':('74-masse','postes.csv','bilan.csv','allocations.csv','jeux.csv','X55-M50.blend','temperatures.csv','comparatif.html'),
 'H73':('73-sequenceur','mesures.csv','bilan.csv','seuils.csv','catalogue.csv'),
 'H72':('72-wroom','Integration.csv','appuis_usb.csv','surfaces.csv','hauteur.csv','pack.csv','usb.csv','drc_usb.csv','kicad.csv','X55.blend'),
 'H71':('71-esp32-s3','assemblage.csv','enveloppe.csv','gardes.csv','broches.csv','alimentation.csv','radio.csv','temperatures.csv','drc.csv','images.csv'),
 'H70':('70-acces-marquage','diagnostic.svg','positions.csv','esd.csv','orientation.csv','budget.csv','sondes.csv','drc.csv','marquage.csv','faisceau.csv'),
 'H69':('69-surface','contour.csv','largeurs.csv','gerber.csv','correspondance.csv','empreintes.csv'),
 'H68':('68-isolement-usb','iso.csv','limites.csv','verification.txt','reperes.csv','traces.py','essais.py'),
 'H67':('67-usb-esp','audit.csv','partage.csv','partageRC.csv','bilan.csv','tests.txt','verification.txt','serigraphie.csv'),
 'H66':('66-autorisation-usb','seuils.csv','surtension.csv','dynamique.csv','commande.csv','filtre.csv','accord.csv','budget.csv','interface.md','temoin.csv'),
 'H65':('65-interface-dvp','marges.csv','fronts.csv','fenetres.csv','bilan.csv','sortie.csv','reseau.csv','broches.csv','budget.csv','empreintes.csv'),
 'H64':('64-masses-nappe','mesures.csv','bilan.csv','sensibilite.csv','cuivre.csv','pistes.csv','temoin.rpt','banc.md','essais.csv'),
 'H63':('63-protection-retour','unites.csv','partiels.csv','commun.csv','marges.csv','budget.csv','serigraphie.csv','erc.rpt','drc.rpt','verification.txt'),
 'H62':('62-mesure-camera','bilan.csv','fenetres.csv','rails.csv','reprise.csv','inverse.csv','polarite.csv','budget.csv','interface.md'),
 'H61':('61-surveillance-camera','bilan.csv','seuils.csv','delais.csv','temps.csv','ordre.csv','budget.csv','interface.md'),
 'H60':('60-autorisation','demarrage.csv','arret.csv','serie.csv','rearmement.csv','budget.csv','delta.csv','fenetre.csv','interface.md'),
 'H59':('59-inhibition','bilan-repli.csv','bilan-schmitt.csv','marges.csv','pwd.csv','catalogue.csv'),
 'H58':('58-marquage','marquage.csv','essais.csv'),
 'H57':('57-arret-camera','bilan.csv','perte.csv','rails.csv','coins.csv','maintien.csv'),
 'H50':('50-boutons','gestes.csv','statique.csv','marges.csv','convertisseur.csv','chronologie.csv'),
 'H51':('51-interruption','irq.csv','bouton.csv','injections.csv','parite.csv','budget.csv','p1e-erc.rpt','p1e-drc.rpt'),
 'H52':('52-maintenance','bilan.txt','ota.csv','retour.csv'),
 'H53':('53-integration','branches.csv','textes-courts.csv','plan-sondes.csv','acces.csv'),
 'H54':('54-configurations','serigraphie.csv','robuste.csv','front.csv','erc.rpt','drc.rpt','catalogue.csv'),
 'H55':('55-secours','coupure.csv','decharge.csv','budget.csv'),
 'H56':('56-double-surveillance','seuil.csv','dynamique.csv','rupture.csv','mr.csv','budget.csv','reperes.csv','erc.rpt','drc.rpt','verification.txt')}
labels={1:'H51',2:'H50 H51',3:'H52',7:'H50 H51',8:'H50 H51',9:'H51 H52',10:'H50 H51',11:'H50',12:'H51 H52',13:'H52',15:'H52',16:'H52',18:'H51 H52'}
for n in range(1,19):
 labels[n]=(labels.get(n,'')+' H53').strip()
 if n in (3,8,9,10):labels[n]+=' H54'
 if n in (2,3,7,9,18):labels[n]+=' H55 H56'
 if n in (2,3,7,18):labels[n]+=' H57 H59 H60 H61 H62 H63 H64'
 if n==9:labels[n]+=' H58 H64'
 if n in (3,4,7,9,18):labels[n]+=' H65'
 if n in (1,2,7,9,18):labels[n]+=' H66'
 if n in (1,7,9,18):labels[n]+=' H67'
 if n in (1,7,9,18):labels[n]+=' H68'
 if n in (6,9):labels[n]+=' H69'
 if n in (1,3,6,8,9):labels[n]+=' H70'
 if n in (2,3,4,6,9,18):labels[n]+=' H71'
 if n in (1,3,4,5,6,8,9):labels[n]+=' H72'
 if n in (2,3,7,9):labels[n]+=' H73'
 if n in (5,6,9):labels[n]+=' H74'
 if n in (6,8,9):labels[n]+=' H75'
 if n in (1,2,7,9,18):labels[n]+=' H76'
 if n in (1,3,6,8,9):labels[n]+=' H77'
 if n in (1,4,5,6,9):labels[n]+=' H78'
 if n in (1,2,7,9,18):labels[n]+=' H79'
 if n in (1,2,7,9,18):labels[n]+=' H80'
 if n in (1,3,6,8,9):labels[n]+=' H81'
 if n in (1,2,5,7,9):labels[n]+=' H82'
 if n in (1,2,7,9,18):labels[n]+=' H83'
 if n in (1,2,5,7,8,9,18):labels[n]+=' H84'
 if n in (1,2,3,4,7,9,18):labels[n]+=' H85'
 if n in (3,4,7,9,18):labels[n]+=' H86'
 if n in (3,4,7,9,18):labels[n]+=' H87'
 if n in (3,4,7,9,18):labels[n]+=' H88'
 if n in (3,4,7,9,18):labels[n]+=' H89'
 if n in (4,7,9,18):labels[n]+=' H90'
 if n in (3,4,7,9,18):labels[n]+=' H91'
 if n in (3,4,7,9,18):labels[n]+=' H92'
 if n in (3,4,7,9,18):labels[n]+=' H93'
 if n in (3,4,7,9,18):labels[n]+=' H94'
 if n in (3,4,7,9,18):labels[n]+=' H95'
 if n in (3,4,7,9,18):labels[n]+=' H96'
 if n in (3,4,7,9,18):labels[n]+=' H97'
 if n in (3,4,7,9,18):labels[n]+=' H98'
 if n in (3,4,7,9,18):labels[n]+=' H99'
 if n in (3,4,7,9,18):labels[n]+=' H100'
 if n in (3,4,7,9,18):labels[n]+=' H101'
 if n in (3,4,7,9,18):labels[n]+=' H102'
 if n in (3,4,7,9,18):labels[n]+=' H103'
 if n in (3,4,7,9,18):labels[n]+=' H104'
 if n in (3,4,7,9,18):labels[n]+=' H105'
 if n in (3,4,7,9,18):labels[n]+=' H106'
 if n in (3,4,7,9,18):labels[n]+=' H107'
 if n in (3,4,7,9,18):labels[n]+=' H108'
 if n in (3,4,7,9,18):labels[n]+=' H109'
 if n in (3,4,7,9,18):labels[n]+=' H110'
 if n in (3,4,7,9,18):labels[n]+=' H111'
 if n in (3,4,7,9,18):labels[n]+=' H112'
 if n in (3,4,7,9,18):labels[n]+=' H113'
 if n in (3,4,7,9,18):labels[n]+=' H114'
 if n in (3,4,7,9,18):labels[n]+=' H115'
 if n in (3,4,7,9,18):labels[n]+=' H116'
 if n in (3,4,7,9,18):labels[n]+=' H117'
 if n in (3,4,7,9,18):labels[n]+=' H118'
 if n in (3,4,7,9,18):labels[n]+=' H119'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H121'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H122'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H123'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H124'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H125'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H126'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H127'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H128'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H129'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H130'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H131'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H132'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H133'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H134'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H135'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H136'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H137'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H138'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H139'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H140'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H141'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H142'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H143'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H144'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H145'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H146'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H147'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H148'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H149'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H150'
 if n in (1,2,3,4,5,6,7,8,9,18):labels[n]+=' H151'
out=[['Fonction','Essai','Dossiers de preuve','Risques complémentaires','État système']]
faults=[['Repère','Fonction','Source','Mode','État']]
for label,(folder,*files) in mapping.items():
 for file in files:assert (src/folder/file).stat().st_size>0
 for n,row in enumerate(rows(src/folder/'AMDEC.csv')[1:],1):
  faults.append([label+'-'+str(n),row[0],folder+'/AMDEC.csv',row[1],row[-1]])
for n,row in enumerate(rows('cycleV.csv')[1:],1):
 assert row[0]=='F'+str(n)
 links=[mapping[label][0] for label in labels.get(n,'').split()]
 out.append([row[0],row[4],' '.join(links) or 'Voir cycleV.csv',' '.join(r[0] for r in faults[1:] if r[1]==row[0]),'Ouvert'])
assert set(x[1] for x in faults[1:])<=set(x[0] for x in out[1:])
for p,data in [('suivi.csv',out),('risques-complementaires.csv',faults)]:
 with open(p,'w') as f:csv.writer(f,delimiter=';',lineterminator='\n').writerows(data)
print(len(out)-1,len(faults)-1)
