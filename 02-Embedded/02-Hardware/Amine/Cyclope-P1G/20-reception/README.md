# Revue d’intégration · Décision avant prototype

**Poursuivre les essais isolés. Suspendre la mise en fabrication, le branchement du capteur et les essais portés.** Le prototype complet n’existe pas encore. Le témoin routé du lot 16 comporte toujours l’AXP2101 et les liaisons caméra directes. Le [schéma intégré](../26-commande/README.md) réunit les fonctions retenues pour les essais. Les anciens bancs restent indépendants. Les assembler en reliant des nets de même nom exposerait notamment à une erreur de tension et à une inversion de faisceau.

## Ce que les élèves peuvent reprendre

|Question|Document à consulter|Interprétation|
|---|---|---|
|Quelles fonctions doit assurer Cyclope ?|[Parcours des neuf fonctions](parcours.csv) et [registre interactif](../10-suivi/index.html)|Choisir une fonction puis l’obligation matériel, logiciel ou mécanique. Les essais de modèle ne valent pas acceptation du service.|
|Quel circuit ouvrir ?|[Témoin USB](../16-paire/KiCad/P1A.kicad_pro), [verrou](../24-detrompage/KiCad/Protege.kicad_pro), [commandes](../21-humidite/KiCad/Limite/Touches.kicad_pro)|Chaque projet a ses propres repères. Identifier une pièce par son lot puis son repère.|
|Comment étudier la charge ?|[Charge et fenêtre CTN](../09-temperature/Reference.pdf), [protection amont](../17-entree/Reservoir.pdf)|BQ24074 et MAX17048 en alternative à l’AXP. Émulateur uniquement. La protection de source et les durées limites restent ouvertes.|
|Comment vérifier le capteur ?|[Rails hypothétiques](../25-interfaces/Interne.pdf), [adaptation des niveaux](../19-catalogue/Interface.pdf), [diagnostic logiciel](../12-interface/README.md)|Conserver l’ESP32-S3. Vérifier la variante OV3660 exacte avant de choisir la tension et la séquence. Le micrologiciel de production n’est pas validé.|
|Quelle maquette examiner ?|[CAO du flanc](../24-detrompage/Cyclope-Verrou.blend), [commandes](../14-commandes/README.md) et [bilan thermique](../15-budget/README.md)|L’encombrement est provisoire. Les cotes maximales de la cellule, son maintien et le refroidissement conditionnent l’architecture.|
|Que peut-on acheter ?|[Contrôle JLCPCB](../28-placement/README.md)|Inventaire chiffré des hypothèses retenues. Exclure toute commande automatique.|

## Couverture et traçabilité

En lançant python3 auditer.py avec KiCad 9.0.8, les projets des répertoires KiCad et Rappel sont contrôlés sur copies temporaires, hors revue initiale. Le [tableau](controle.csv) contient 64 projets. Sur 62 ERC, 59 passent et trois retrouvent les mêmes dix broches U1 sans instruction confirmée. Sur quarante DRC, treize cartes routées passent aussi la parité et deux contrôles concernent les empreintes isolées DCT et RJW. La [carte principale placée](../28-placement/README.md) conserve 376 liaisons à router. La [première reprise du convertisseur](../29-conversion/README.md) en laisse 349. Les [essais de routage](../30-liaisons/README.md) en laissent 133 et 115. Les trois [plans de batterie](../31-batterie/README.md) en laissent chacun 112. Le [routage interne](../32-interne/README.md) en laisse 91 et 87. Le [plan VIO](../33-vio/README.md) en laisse 81 et 80. La [reprise des horloges](../34-horloges/README.md) en laisse 81, 83 et 85. La [distribution du lot 35](../35-distribution/README.md) en laisse 85 et 84. Les [vias remplis](../37-donnees/README.md) ramènent ces nombres à 61 sur six couches et 46 sur huit couches. Le [bus image](../38-dvp/README.md) laisse 40 connexions ouvertes. La [synchronisation côté ESP32](../39-commandes/README.md) en laisse 33. Le [lot 40](../40-amortissement/README.md) en laisse 34 dont TP12. Le [lot 41](../41-arret/README.md) rétablit STOP et BAT_SCL et en laisse 30. La [reprise du chargeur](../42-charge/README.md) en laisse 25. Les [rappels](../43-rappels/README.md) conservent 25 ouvertures. Le [lot 44](../44-commutation/README.md) en laisse 23. Case vide lorsque le support ne permet pas le contrôle. Aucun marquage NC ajouté pour forcer le résultat.

Le registre comporte 65 scénarios ouverts après les [dix ajouts](AMDEC.csv) des lots 20, 26, 34, 37, 41 et 42. Les indices sont proposés pour prioriser les actions. Toute fermeture exige une référence de configuration, un protocole, une limite approuvée, des résultats traçables et une réévaluation du risque résiduel. Refaire le calcul du registre avec python3 ../10-suivi/generer.py. Le nombre de cas LTspice inclut les régressions et les échecs. Il ne représente ni un taux de réussite ni des appareils testés.

## Conditions pour figer le schéma commun

1. Obtenir la configuration de démarrage et le traitement des broches inutilisées de l’AXP, ou qualifier sur émulateur le couple BQ24074 et MAX17048. Exiger les données du pack protégé, la CTN, les limites de courant et la géométrie après vieillissement.
2. Exiger le plan de la nappe et la fiche électrique du module assemblé. Fermer la protection contre un régulateur défaillant et le séquencement d’arrêt avant toute acquisition. Vérifier l’image recadrée et sa fraîcheur sur téléphone.
3. Vérifier le verrou, le retour de masse, les deux alimentations et l’absence de réveil par USB sur matériel. Corriger la possibilité de départ sur humidité. Valider le courant d’appel, les défauts amont et le comportement de la source.
4. Dimensionner le boîtier suivant les mesures de consommation et les températures limites approuvées. Qualifier les deux orientations, la rétention, les vibrations et l’étanchéité après vieillissement. Tester le produit fermé selon le [plan ESD](../02-esd/README.md). Enregistrer les échecs avant toute modification des cotations.

## Remplir le suivi des preuves

Compléter [preuves.csv](preuves.csv) sans modifier les quatre premières colonnes. Renseigner la révision, le protocole exécuté, les limites approuvées, les mesures et la référence du fichier de preuve relatif au dossier P1G. Passer par les décisions « En essai » ou « À revoir » selon le résultat. La décision « Clôturé » appartient à la revue technique après vérification de l’efficacité de la mesure et acceptation du risque résiduel. Renseigner le nom du responsable de cette décision et les nouvelles notes de 1 à 10. Les champs initiaux du registre restent disponibles pour comparaison. Le contrôle automatique vérifie la présence des informations et du fichier, sans valider le contenu de la preuve.

Régénérer le registre depuis P1G avec python3 10-suivi/generer.py puis lancer python3 20-reception/verifier_dossier.py. Le formulaire de saisie est conservé. Un changement de la configuration testée impose de revoir les preuves concernées.
