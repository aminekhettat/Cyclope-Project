# Cyclope GEN3 · H121 · Première monocarte routée sur copie

**Revue d’intégration uniquement. Ne pas fabriquer ni alimenter.** Le contour H72 reçoit les 166 empreintes. L'interconnexion et le respect de 50 g restent à démontrer. Les branches de calcul héritées et les CAO d’origine sont conservées.

[Schéma PDF](Schema.pdf) · [Projet KiCad](KiCad/Cyclope.kicad_pro) · [PCB](KiCad/Cyclope.kicad_pcb) · [Vue des deux faces](Carte.svg) · [Assemblage Blender](Montage.blend) · [Exigences](exigences.md) · [AMDEC](AMDEC.csv)

## 1. Périmètre et nomenclature

Une carte de 51,50 × 19,55 mm avec 0,90 mm supplémentaires sur 30,50 mm, soit 1 034,275 mm² et une largeur locale de 20,45 mm. Épaisseur 1 mm. F.Cu et B.Cu accueillent les composants et pistes, In1.Cu la masse et In2.Cu le 3,3 V. Les découpes autour des vias imposent encore une revue des retours de courant.

[BOM complète](BOM.csv) et [groupement par code JLCPCB](Achats.csv). 135 pièces à poser, 50 codes, 30 points de test sur cuivre et R33 non montée. À périmètre des pièces codées, +51 pièces et +16 codes face à P1E documentée en P1F, −73 pièces et −16 codes face à P1G. La réduction reste insuffisante face à P1E. Pack et module optique hors PCBA. Codes issus des dossiers, devis, disponibilité et pose double face à confirmer. Les résistances et condensateurs utilisent 0402 à 0805.

- U4 ESP32-S3-WROOM-1-N16R8, U1 AXP2101 et U3 TPS63802 sur VSYS. Pas de verrou dédié de marche. Les sorties caméra restent conditionnées. La LED D9 est celle de charge, option RGB en attente.
- U95 à U97 TXU0104 sur les onze retours vidéo. Les entrées directes à 2,8 V n’ont pas de marge garantie établie sur tous les coins. Les trois boîtiers sont retenus provisoirement. XCLK via U161 et commandes en drain ouvert sous DOVDD. Cœur 1,5 V via U153 après D481. Le drapeau ERC sur VIN_D déclare une source après diode. Il ne valide ni la chute ni la régulation.
- J2 FH12 24 contacts et J3 JST ACH 3 points. Vérifier physiquement la correspondance inversée H117, les alimentations du module exact et le détrompage du faisceau avant toute mise sous tension. Les NC explicites du PMIC nécessitent la validation du profil usine.

## 2. Contrôle de la copie 08322d9

| Contrôle | Résultat et interprétation |
|---|---|
| [ERC](erc.rpt) et [réseaux XML](nets.xml) | 0 erreur, 0 avertissement. 527 broches et 99 réseaux fonctionnels comparés à la table logique. |
| [Placement](Implantation.csv) et [DRC initial](placement.rpt) | 398 liaisons ouvertes avant cuivre. Aucun chevauchement de cours techniques détecté. La boîte U4 inclut son exclusion RF. |
| [DRC après remplissage et parité](drc.rpt) | 0 écart de parité. 120 erreurs de connexion sur 69 réseaux. Aucun autre type d’erreur. 112 avertissements dont 49 marquages sur cuivre exposé et 63 recouvrements. Aucun repère supprimé. |
| [Pistes](pistes.txt) | 909 segments, 1 033,97 mm cumulés hors vias, 210 vias traversants de 0,40/0,20 mm. Largeurs de 0,13, 0,18 et 0,24 mm. Règle d’isolement 0,15 mm, recul cuivre 0,50 mm. Revoir courant et échauffement avant validation. |

[Extrémités manquantes](Ouverts.csv) et [longueurs et vias par réseau](Reseaux.csv). La diminution de 398 à 120 vaut 69,85 % des liaisons initiales. Le travail restant n’est pas proportionnel à ce chiffre. Le premier essai 5fd4c7d laissait 133 liaisons et 328 avertissements. Après reprise mécanique, le tri par longueur au sein des priorités et le déplacement des repères ont amélioré le bilan. Les compteurs internes du routeur sont indicatifs. Seul le DRC après remplissage fait foi.

1. Reprendre en premier GND (4), VSYS (5), VBUS (1) et ESP_EN (6). Vérifier également l’accès aux pastilles thermiques, les boucles de conversion et l’implantation des protections. La connexion V33 ne garantit pas la qualité de son plan.
2. Replacer les traducteurs avec leurs découplages C91 à C96 selon les rangs réels de J2 et U4. Seule D5 est continue sur ses deux tronçons, 5,953 et 17,496 mm via U96. PCLK est ouvert des deux côtés. XCLK et SCCB sont incomplets. Réserver ces couloirs et la paire USB avant de redistribuer les points de test. Aucune conclusion de timing sur ces tronçons.
3. Réduire les vias, contrôler le plan de retour et les paires, puis reprendre les 112 défauts de marquage. [Carte.svg](Carte.svg) centre les repères pour lecture, indépendamment de la sérigraphie. Ne pas déduire une conformité JLCPCB du DRC actuel.

## 3. Intégration dans le gabarit H78

[Volumes](Volumes.csv) et [jeux](Jeux.csv) en mm. La copie Blender associe le pack H78 aux volumes caméra et connecteurs H119. Enveloppe d’essai hors pince 105,5 × 30 × 17 mm, soit +5,5 / +1 / +1 mm face à la RFQ. La coque initiale reste à respecter tant que l’agrandissement n’est pas validé. Les contrôles utilisent les rectangles d’empreintes et des hauteurs hypothétiques par famille dans montage.py. Les distances sont nominales, sans empilage de tolérances, ni modèle exact de chaque pièce.

- J2 et J3 sur B.Cu, centres X/Z de 16,55/−2,25 et 23,05/−0,70. Séparation des contours 0,25. Verrou ouvert et guide J3 distants de 3,50. Guide à 0,70 de SW3, 0,85 de R38. Le verrou monte à Y 9,10 pour une cavité finissant à 7,30. Ouvrir le capot pour l’actionner. Contrôler la course et les doigts avec le faisceau en place.
- Nappe à Y 5,00, butée X 16,55. [H119](../119-butee/verification.txt) donne 12,800 − 12,78179 = 0,01821 mm de réserve au plus court. Jeu latéral centré 0,035 mm par côté au nominal, interférence possible de 0,030 mm au pire. Les contacts restent à 0,481 des autres empreintes. Confirmer le col, la surface des contacts et l’ouverture optique décalée avant de figer.
- Les trois réservations de boutons et les appuis gardent au moins 0,30 après correction. J1 à 0,35 de C11 dans le gabarit. Vérifier le branchement avec la fiche réelle. La protection du pack commence à X 59,5, soit 1,50 après le PCB. La poche gonflée de 15 % commence 3,50 après le PCB. [H78](../78-autonomie/jeux.csv) donne 0,735 en Y et 0,75 en Z pour le cas haut avec protection de 2 mm. Rayon des fils et accès tactile non qualifiés.
- L’antenne finit à Z 13,25, soit 0,70 sous la limite intérieure. Aluminium à 5,90 de l’antenne. L’exclusion cuivre du module est présente. Vérifier au banc RF avec coque, pince et tête. Plaque compacte conservée en étude. Il manque la validation thermique peau et cellule ainsi que les essais d’usage, de vibration et d’étanchéité.

## 4. Masse et décision

[Masse.csv](Masse.csv) reprend H74, H78 et H81, y compris 0,020 g d’ancrage et 0,100 g d’incertitude au maximum. Avec pack nominal de 22 g, estimation nominale héritée de 43,056 g. Au maximum de 23 g, 51,044 g tout inclus, marge −1,044 g. Avec pack haut de 27 g, 55,044 g, marge −5,044 g. Le modèle maintient initialement le forfait composants et brasure de H74. Les scénarios à 5 et 10 mg par pièce ajoutée illustrent une sensibilité, sans constituer des masses garanties.

Les [plafonds H78](../78-autonomie/contrat_parois.csv) donnent 49,521 g uniquement si chaque poste est tenu. Le PCBA plafonné à 7,900 g laisse 0,625 g après PCB haut, WROOM, connecteurs et boutons, contre 1,350 g au forfait haut des autres composants et brasure. **Marge réelle inconnue.** Peser le PCBA et obtenir les maxima par lot avant de choisir la plaque ou d’approuver le pack.

## 5. Reproduction

Ouvrir Cyclope.kicad_pro dans KiCad 9.0.8. Sur une copie, exécuter `python3 -B audit.py`, `bash check.sh` puis `python3 -B bilan.py`. Le remplissage est enregistré par cuivre.py. Après édition, remplir les zones dans KiCad avant contrôle. La régénération complète écrase la copie. Elle utilise Python avec pcbnew et NumPy, g++ C++20 et un répertoire TMPDIR accessible. Créer un sous-dossier vide h118cont dans TMPDIR puis exécuter `python3 -B ../118-contour/base.py "$TMPDIR/h118cont"`, `bash schema.sh`, `bash relance.sh` et `python3 -B vue.py`. Pour Blender 5, lancer `blender -b ../78-autonomie/Pack102540.blend -t 1 --python-exit-code 1 -P montage.py`. Aucune simulation supplémentaire sur les réseaux incomplets. Reprendre les transitoires ciblés après fixation des charges et longueurs.
