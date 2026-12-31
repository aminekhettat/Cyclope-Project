# F5, F6 et F7 · Température de coque et arrêt autonome

**Garder ce montage pour essais sur mannequin.** Le verrou arrête la caméra dans le modèle lorsque la paroi chauffe. Une rupture du fil de commande peut rendre la protection inopérante. À 35 °C, la puissance modélisée du produit empêche de garantir les deux heures de service. Aucun essai au contact humain ni aucune qualification thermique ne sont acquis.

[Schéma PDF](Tempe.pdf) · [Carte KiCad](KiCad/Tempe.kicad_pro) · [Implantation Blender](Cyclope-Tempe.blend) · [Composants par carte](nomenclature.csv) · [Relevé de stock pour deux cartes](catalogue.csv)

## 1. Partir du besoin d’usage

Le modèle reprend le [lot 57](../57-coque/README.md) sans pont thermique et avec une tension pack de 3,7 V. La puissance électrique est intégralement convertie en chaleur. Le [banc sans coupure](budget65.cir) fait varier le courant, la convection, la surface dégagée, le support et l’ambiance. Chaque case ci-dessous indique le dernier courant de la grille qui reste strictement sous la température indiquée dans **tous** les huit montages à cette ambiance. Ce sont des points de simulation. Une interpolation nécessiterait un modèle thermique recalé.

|Ambiance|Sous 36 °C|Sous 39 °C|Sous 42 °C|
|---|---:|---:|---:|
|25 °C|100 mA|150 mA|200 mA|
|35 °C|12 mA|50 mA|60 mA|

![Enveloppe thermique sans coupure à 35 °C](puissance.svg)

Les [profils radio du lot 15](../15-budget/radio.csv) commencent à 98,4 mA, soit 364 mW contre 222 mW à 60 mA. Même le profil le moins consommateur dépasse le dernier point commun sous 42 °C. Cet écart concerne la puissance dissipée pendant le port. Augmenter la capacité de la cellule ne le résout pas. Le filtre de 42 °C est exploratoire et ne constitue pas un seuil de sécurité.

Le [banc avec coupure](surface65.cir) conserve la convection faible et l’obstruction forte. Deux températures de déclenchement encadrent le calcul à sec. À 35 °C et 250 mA, la durée simulée avant coupure varie de 58 à 372 s. Le pic après inertie atteint 42,33 °C. Sur les cinq courants de 60 à 320 mA à cette ambiance, les maxima sont de 40,08, 41,06 et 43,32 °C pour des retards modélisés par des constantes de temps de 3, 30 et 120 s. Trois cas à 120 s dépassent 42 °C. Si les deux capteurs restent à la température de l’air, le montage laisse fonctionner le produit.

Ce modèle thermique impose la mémorisation de l’arrêt. Les nœuds point et avant représentent un point chaud et une moyenne de zone. Ils ne décrivent pas chaque flanc séparément. La position du vrai maximum sous la coque, la dissipation des circuits ajoutés, le contact avec la peau et l’inertie de l’adhésif nécessitent des mesures. Les 400 µA de veille sont une hypothèse globale après coupure.

## 2. Déclencher sans logiciel

Une carte par flanc relie trois plages aux [contacts 1, 2 et 3 du verrou](../24-detrompage/plages.csv), respectivement SYS, GND et MR_N. Chaque [LM393LV](https://www.ti.com/lit/ds/symlink/lm393lv.pdf) possède deux sorties à drain ouvert reliées à MR_N. Elles peuvent forcer l’arrêt même si le logiciel ne répond plus. Le [TPS3808](https://www.ti.com/lit/ds/symlink/tps3808.pdf) accepte un niveau bas sous 0,3 × SYS. La sortie du superviseur efface ARM puis RUN. La charge hors port reste gérée séparément par le [lot 64](../64-reprise/README.md).

La tension TEMP vaut SYS × RT1 / (100 kΩ + RT1). HOT vaut SYS × 68/188. À leur intersection, RT1 vaut 56,67 kΩ. La limite haute OPEN vaut SYS × 168/188. Une CTN ouverte ou en court-circuit sort de la fenêtre. Un froid intense peut également bloquer la marche. La [table Murata](https://datasheet.lcsc.com/lcsc/Murata-Electronics-NCU15XH103F60RC_C237326.pdf#page=13) donne 100 kΩ et B25/50 de 4 250 K à ±1 % pour la [C71280](https://jlcpcb.com/partdetail/C71280). Les six références du montage étaient disponibles au relevé. La variante C109352 indisponible est exclue.

Les [96 balayages](seuil.csv) croisent deux chaînes extrêmes de résistances, dispersion de la CTN, offset de ±3 mV, alimentation et fuite de SYS vers TEMP. Le déclenchement va de 36,26 à 38,52 °C à sec, de 38,42 à 40,71 °C à 1 MΩ et de 52,66 à 55,26 °C à 100 kΩ. La dernière plage est une extrapolation de la loi B. Un film humide peut masquer une surchauffe. La consommation permanente des deux cartes à 4,4 V et 25 °C vaut environ 291 µA avec 50 µA par comparateur et les diviseurs nominaux, hors sortie active. Cela représenterait près de 7 mAh par jour. Mesurer aussi la veille complète.

## 3. Vérifier la mémoire d’arrêt

Le [banc électrique](verrou65.cir) reprend les deux bascules, le relâchement, les temporisations et les commutations USB du lot 21. Le retour de MR_N utilise un retard de 180 ou 420 ms. Le seuil de décision du modèle est fixé au niveau bas garanti. Chaque ligne correspond à 12 essais par scénario. Le défaut d’un seul canal est exercé, l’autre face est supposée inactive.

|Scénario|Résultat sur EN|
|---|---|
|0 · Température normale|12 mises en marche, toutes maintenues|
|1, 3, 4, 6, 9 · Chaud, CTN ouverte ou court-circuitée, fuite 10 kΩ vers MR_N, chaud permanent|Arrêt dans les cinq séries. Aucun réveil observé après la coupure|
|2, 8 · Chaud pendant l’appui ou avant la demande|Démarrage empêché|
|5 · Fil de sortie rompu|12 pertes de la coupure|
|7 · Pont de 100 Ω de SYS vers MR_N|Niveau bas non garanti. Le modèle laisse les 12 produits en marche|

Les fenêtres de contrôle portent sur les [tensions simulées](verrou.csv) jusqu’à 5,5 s. Le court-circuit de 100 Ω sort du domaine de caractérisation du comparateur. La position réelle du seuil dans la bande indéterminée reste inconnue.

## 4. Intégrer et éprouver

Deux circuits double face de 17 × 10 × 0,8 mm, composants sur une face, sont placés entre X = 22,5 et 39,5 mm. Le dos est prévu contre la paroi intérieure avec une couche de résine de 0,2 mm. Les centres des CTN sont à X = 25 et 37 mm. Le contrôle Blender teste les intersections de surfaces avec l’assemblage du lot 63, dont le cuivre et les encombrements sont repris au lot 64. Aucun conflit de surface n’a été trouvé. Les fils, rayons de courbure, tolérances, comportement RF, décollement et étanchéité restent à instruire. Le petit circuit nécessite une étude de mise en panneau.

Sur mannequin, comparer les deux sens de montage à 25 et 35 °C, en capturant températures externes, températures de sonde, tension MR_N, ARM, RUN_EN, 3,3 V et courant. Refaire le test après vibrations et exposition à l’humidité. Simuler un logiciel figé, interrompre chaque fil sur émulateur, imposer le refroidissement puis reconnecter l’USB sans toucher au poussoir. Vérifier ensuite une nouvelle commande volontaire. Écarter le montage si le défaut de liaison peut passer inaperçu. Les deux faces doivent être contrôlées avant tout essai de port.

## Reproduire

Exécuter bash verifier.sh sous KiCad 9 avec pcbnew et NumPy. Le schéma comporte 25 broches vérifiées. [ERC](erc.rpt), [DRC et parité](drc.rpt) ne signalent aucune violation. Relancer les quatre bancs dans LTspice et exécuter python3 bilan.py. Les [208 lignes du budget](budget.csv) et les [360 lignes thermiques](surface.csv) complètent les deux essais électriques. Pour la géométrie, lancer python3 enveloppe.py puis ouvrir le fichier Cyclope-Double.blend du lot 63 dans Blender en arrière-plan avec le script assemblage.py depuis ce dossier.
