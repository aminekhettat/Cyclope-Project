# 86 · Empêcher le retour de courant de EN vers RUN

**Décision de revue — réserver la paire 86 aux essais.** La diode D5 limite la réalimentation du verrou par une fuite USB. Deux marges restent insuffisantes. Une montée rapide de SYS peut autoriser le convertisseur sans appui et une chute directe élevée dans D5 peut empêcher un démarrage demandé.

[Schéma du verrou](Protege.pdf) · [Schéma principal, feuille 3](Principal.pdf) · [Verrou KiCad](KiCad/Protege.kicad_pro) · [Principale KiCad](KiCad/Marge/Principal.kicad_pro) · [Montage Blender](Cyclope-Diode.blend)

## Suivre le signal

1. Au repos, SYS tire INH vers le haut par R42. Q2 conduit et décharge EN à travers R43. Si SYS est absent, cette protection est indisponible.
2. Avec une fuite entre USB5 et EN, le courant pouvait traverser R7, alimenter la sortie RUN et commander Q1. Q1 tirait alors INH vers la masse. Sur le verrou 86, D5 présente sa cathode à EN et son anode à R7. Elle coupe ce trajet inverse dans le modèle.
3. Sur appui validé, RUN commande Q1 et alimente EN via R7 et D5. La chute dans D5 réduit la marge. Avec R9 et R41 de 5,1 kΩ en parallèle, la charge vaut 2,55 kΩ. Pour une source de 2,4 V avec 120 Ω internes, une diode de 1 V et R7 de 330 Ω, on attend environ 1,19 V sur EN.

|Carte|Changement depuis la paire 85|Raison|
|---|---|---|
|Verrou|Ajout 1N4148WS D5, R7 de 1 kΩ à 330 Ω|Isoler RUN et compenser une partie de la chute directe|
|Verrou|R27 de 330 à 68 Ω, C4 de 10 à 3,3 nF|Abaisser INH en marche et accélérer la décharge de EN|
|Principale|R42 de 10 à 2,2 kΩ, C41 de 2,2 µF à 10 nF|Activer plus vite la protection. Le courant de maintien passe d’environ 0,43 à 1,94 mA sous 4,4 V, soit environ 3 mAh supplémentaires sur deux heures de marche|

## Lire les 708 cas LTspice

Le [TPS63802, section 6.5](https://www.ti.com/lit/ds/symlink/tps63802.pdf) spécifie EN bas à 0,4 V maximum et haut à 1,2 V minimum. Entre les deux, l’état reste indéterminé. Le seuil montant minimal de sous-tension de 1,60 V sert de début de surveillance. Le démarrage recommandé demande au moins 1,8 V. Sur reprise avec sortie déjà établie, examiner également la colonne uvmax dès 1,2 V. Les tests observent la commande et ne modélisent pas la production effective de V33.

|Fichier et nombre de cas|Observation|Interprétation|
|---|---|---|
|[Comparaison](balayage.csv) · 144|Première exploration avec R7 de 1 kΩ et R42 de 4,7 kΩ. Sans isolation, AON peut monter à 2,2 V avant SYS. Avec D5, environ 1 µV. La colonne expose commence ici à 1,8 V.|La protection interne de la sortie est supposée. Ce résultat dépend du courant inverse réel.|
|[Pentes](vitesse.csv) · 108|Retenir les lignes rappel 2200, amort 22 et capa 1e-08. Avec 1 kΩ vers USB5 et SYS retardé de 2 ms, le maximum de EN après 1,6 V vaut 3,785 V à 5 µs, 0,130 V à 20 µs et 0,119 V à 50 µs, arrondis par excès.|À 5 µs, exposition au-dessus de 1,2 V pendant 0,56 µs au plus. À 20 µs, le pire uvmax atteint encore 3,78 V. Tester les reprises partielles.|
|[Marche et arrêt](compact.csv) · 200|Mode 0 à sec, EN atteint au moins 1,898 V en marche. Sous 1 kΩ, moins de 0,115 V après arrêt. Sous 100 Ω, jusqu’à 0,959 V.|Refuser la qualification sous contamination sévère. Le pic dans R43 atteint 141 mA sous 1 kΩ en mode 0. Vérifier la puissance impulsionnelle.|
|[Câble](coupure.csv) · 64|Après ordre d’arrêt, maximum inférieur à 0,116 V entre 14 et 18 ms. Ouvrir EN seul en marche avec une fuite de 1 kΩ peut laisser 4,397 V sur EN.|La rupture du fil EN seule ne garantit pas la coupure tant que INH reste libéré.|
|[USB](prise.csv) · 144|Sous fuite de 1 kΩ, commande basse au plus 0,154 V, commande haute au moins 1,301 V. À sec en fonctionnement, le minimum est de 1,586 V avec les fils intacts.|Contrôler le rebond de masse et la grille de Q2. Les fronts sont imposés.|
|[Défauts de D5](defaut.csv) · 48|Panne 0 saine, 1 ouverte, 2 inversée, 3 court-circuitée. En état sain à sec, le cas 2,4 V et chute fixe de 1 V donne 1,186 V. Ouverte ou inversée, la diode bloque la marche à sec.|Une fuite peut masquer un défaut d’assemblage. Tester à sec avant injection. Le court-circuit rétablit le trajet inverse.|

Les deux premiers modèles utilisent des MOS simplifiés, un régulateur idéalisé et des capacités parasites estimées. À titre d’échelle, charger 10,5 µF de 0 à 4,4 V en 5 µs demanderait 9,24 A moyens. Mesurer les pentes au connecteur batterie et au rétablissement du chargeur avant de restreindre le domaine. Les cas simulés ne donnent aucune probabilité de défaillance.

## Reproduire et décider

Rejouer les six fichiers .cir dans LTspice 26 puis exécuter `bash verifier.sh` depuis ce dossier avec KiCad 9, pcbnew, Shapely et Blender 5. [Synthèse](bilan.txt) et [contrôles de continuité](controle.txt). Les cartes sont déjà routées. Les scripts variante.py et cuivre.py reconstruisent les projets depuis le lot 85 et l’export Protege.xml. Les six [conducteurs](liaisons.csv) gardent la broche 6 réservée à INH.

Les deux ERC et DRC avec parité sont vierges. La carte principale garde les pistes et vias du lot 85. Le verrou compte 103 vias. Après déplacement de SAFE, la [distance à AON](voisinage.csv) retrouve 0,25 mm sur la face avant. La note de compatibilité de la feuille 3 a été corrigée après réexport pour indiquer la paire 86. Blender ne détecte pas de collision de l’enveloppe nominale de D5. Les tolérances, vibrations, étanchéité et températures restent à vérifier. La [liste consolidée](ensemble.csv) compte 207 positions d’achat et 63 codes. Les [six références modifiées](catalogue.csv) étaient indiquées disponibles chez JLCPCB lors de la lecture, dont la [1N4148WS C2128](https://jlcpcb.com/partdetail/C2128). Recontrôler le stock avant commande.

Sur émulateur limité en courant et charge fictive, enregistrer USB5, SYS, AON, RUN, INH, EN et V33. Vérifier l’absence de V33 sans appui, le démarrage volontaire et la coupure après relâchement selon la séquence du verrou. Répéter à froid et à chaud, batterie vide puis reprise partielle, USB maintenu ou retiré. Contrôler D5 dans les deux sens hors tension. Refaire le [protocole ESD](../02-esd/README.md) après intégration. IN41 et IN42 restent ouverts.
