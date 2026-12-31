# H35 · Raccorder le pack protégé sans carte auxiliaire

**Décision d’étude.** Retenir le JST ACH pour le prochain essai d’intégration. Proposer au fabricant du pack la MF55 103F3950 pour la variante B uniquement. Le gain en hauteur permet un trajet de fils dans la coupe RFQ. La marge de 0,05 mm dans le scénario de dilatation interdit de valider la fixation. Aucun achat ni changement de la carte produit.

![Coupe et réserves calculées](coupe.svg)

[Blender, trajet seul](Pack.blend) · [Blender, pack et sonde](MF55.blend) · [Jeux](jeux.csv) · [BOM projetée](projection.csv) · [AMDEC](AMDEC.csv) · [Reproduction](rejouer.md)

## 1. Choix de J3 et du faisceau

Le [JST ACH](https://www.jst.com/wp-content/uploads/2025/12/eACH-1.pdf) se monte par le dessus et laisse sortir les fils parallèlement à la carte. Pour trois contacts, JST indique 2 A avec AWG28, 10 mΩ par contact au départ et 20 mΩ après essais environnementaux. La hauteur de 1,4 mm laisse 1,3 mm côté coque au-dessus du PCB. Les repères et les vues du dessin fabricant doivent être confirmés sur une paire physique avant commande.

|Élément|Choix d’essai|Motif|
|---|---|---|
|J3 de P1E|[PH C160353](https://jlcpcb.com/partdetail/C160353), 0,1370 à 0,2519 USD|Sur l’autre face à X 14,04. Le maintien de cette position impose une traversée proche de l’optique et de l’électronique|
|J3 proposé|[BM03B-ACHSS-GAN-ETF(LF)(SN) C5118705](https://jlcpcb.com/partdetail/C5118705), 0,2073 à 0,3919 USD|Corps 4,3 × 5,4 mm. En stock au relevé. Aucun courant de repos propre|
|Fiche pack|ACHR-03V-S, trois SACH-003G-P0.2|Faisceau fourni serti, isolé et contrôlé par le fabricant du pack. AWG28, diamètre extérieur 0,50 à 0,63 mm, rétention et détrompage à tester|

Prix catalogue hors assemblage du faisceau et hors taxes. [Relevé](catalogue.csv). Conserver le brochage électrique P1E. En regardant les coordonnées du boîtier, le contact 1 BAT+ est à Z +0,8, le 2 TS à −0,4 et le 3 BAT− à −1,6 mm. Les trois pastilles sont à X 20,125 mm. Ne pas déduire le sens du câble de la couleur des fils. Contrôler polarité, résistance TS à température connue, isolation et sertissage avec un gabarit indépendant avant toute connexion au produit. La masse de la CTN doit correspondre au retour externe du pack protégé. Ne pas contourner ses transistors de protection.

## 2. Contrôle du placement et du volume

Les deux [originaux du 30 décembre](../01-faisabilite/sources.txt) sont inchangés. Leurs cotes de poche diffèrent. La coupe Integration retient la LP112442 et sert au modèle. Chambre X 51 à 99, Y −7 à +7, Z −13,5 à +13,5 mm. Aucun changement de contour. Le boîtier reste à 100 × 29 × 16 mm hors pince.

- Sur copie temporaire de P1E, J3 à X 25,8 chevauchait les vias de U4. À X 22 et Z −0,4 sur B.Cu, fils vers X croissant, il reste [14 violations](initial.rpt) avant déplacement des composants voisins. La [variante finale](placement.py) conserve D8 et déplace seulement R12, R13, TP9 et TP14 à TP16. Vérifier l’accès des pointes, l’ESD et les longueurs de bus lorsque la carte sera définie. Les deux fixations de même nom MP dans la bibliothèque sont distinguées en M2 et MP pour correspondre aux deux pastilles sans connexion du symbole existant.
- KiCad 9.0.8, quatre couches. [ERC](erc.rpt) identique à H19 à la date près, dix erreurs préexistantes. [DRC et parité](final.rpt) au filtre erreurs, zéro violation géométrique, zéro écart de parité et 235 non-connectés après retrait des pistes, vias de routage et zones de la copie. Le contour de cette vérification est celui du témoin P1E. Le rectangle 42 × 19 reste soumis aux écarts U4 de H20. Aucun nouveau routage.
- Les [obstacles](obstacles.csv) utilisent les rectangles KiCad sans texte et des hauteurs d’étude non contractuelles. Les courbes RFQ indicatives sont masquées. [112 profils](trajets.csv) combinent huit hauteurs et quatorze décalages latéraux. Trois fils de rayon 0,315 mm suivent deux rampes en cosinus. Le calcul retranche 0,028 mm pour le demi-pas d’échantillonnage majoré. Pas de modèle de rigidité ni de dynamique.
- Meilleur profil testé, hauteur Y 6,4 mm et décalage Z −0,35 mm. Longueur d’axe libre 30,27 mm par fil, hors sertissage et terminaison. Rayon minimal théorique 5,05 mm, à soumettre au câblier. Le trajet sans décalage à Y 6,3 empiète de 0,031 mm sur l’enveloppe de C3. Le profil corrigé laisse 0,212 mm à J1, 0,216 à C3 et 0,257 à la coque. Prévoir un maintien isolant et vérifier son jeu, sa tenue aux vibrations et l’absence de pincement. Les obstacles et fils ne valent pas modèles STEP. En particulier, le point de sortie de fiche et le dégagement d’insertion à coque ouverte restent à mesurer.

## 3. Poche, protection et thermistance

[Comparatif de 63 lignes](enveloppe.csv) du tableau local, axe longitudinal conservé. Le [catalogue LiPol](https://lipolbattery.com/LiPo-Battery-1000mAh%2B.html) donne 1 250 mAh et 11 × 24 × 42 mm pour LP112442. Il manque le plan du pack fini, le courant garanti, le gonflement admissible et les seuils de la protection. Les comparaisons supposent 1 mm pour la CTN et sa colle sur une grande face et recentrent cette enveloppe. Six cellules ont des jeux strictement positifs au nominal. Avec 2 mm supplémentaires en longueur pour la protection, 5 % en épaisseur, 0,2 mm d’habillage et 0,3 mm de réserve par face, seule LP112442 reste positive, de 0,225 mm. À 10 % elle échoue de 0,05 mm.

Le second fichier Blender [teste une sonde plus mince](pack.csv). La cellule occupe X 56 à 98 et est décalée de +0,4 mm en Y. Le volume de protection à X 54 à 56 appartient au pack prémonté. Il reste à confirmer que le fournisseur intègre cette protection sans carte additionnelle contraire à la consigne monocarte. La MF55 occupe 26 × 5 × 0,7 mm avec 0,1 mm de colle sur la poche. La liaison des queues métalliques à la protection et leur isolation ne sont pas incluses. Placement à étudier avec le fabricant, sans appui ponctuel sur la cellule.

Avec ces seules hypothèses et 10 % de dilatation symétrique, la chaîne Y requiert 12,1 + 0,8 + 2 × (0,2 + 0,3) = 13,9 mm sur 14 mm. Reste 0,05 mm par côté. À 15 % le montage échoue. Pour réserver encore 0,25 mm par côté après ces allocations, exiger une épaisseur de cellule dilatée au plus égale à 11,7 mm ou revoir le maintien et la composition des couches avec le fabricant. Il s’agit d’un objectif d’étude. Pas de charge en compression pour gagner du volume. Conserver la sonde collée sur la grande face isolée et vérifier la fidélité au point chaud en présence du diffuseur.

## 4. Compatibilité électrique de la sonde

La [Semitec 103JT](https://www.semitec-global.com/uploads/2022/01/P9-JT-Thermistor.pdf) de 0,5 mm au plus, [C497231](https://jlcpcb.com/partdetail/C497231) hors stock, présente une pente différente. Avec les dispersions du [BQ25628](https://www.ti.com/lit/ds/symlink/bq25628.pdf) de H09 et une interpolation logarithmique en température inverse, le [calcul](sonde.txt) demande simultanément une résistance réelle ≥9 711 Ω à chaud et ≤9 637 Ω à froid pour garantir 0 à 45 °C dans ce modèle à résistance unique. Ce calcul exclut ce montage d’essai. La B3950 [Adafruit 4890](https://www.adafruit.com/product/4890) constitue un autre témoin de 0,5 mm. Privilégier la référence disponible chez JLCPCB et qualifiable par le fabricant du pack.

La [MF55 103F3950 C394027](https://jlcpcb.com/partdetail/C394027) coûte 0,1098 à 0,2284 USD au relevé. [Fiche Shiheng](https://datasheet.lcsc.com/datasheet/pdf/f36bccf85d58bfcb9e5d5cf4fcd1b688.pdf), plan page 2 et tables en annexe. La désignation MF72 dans l’introduction contredit l’en-tête MF55, faire confirmer la révision. La simulation utilise les deux courbes extrêmes de résistance du fabricant, interpolées par degré, dans un circuit statique. Aucun modèle thermique de cellule ni macromodèle constructeur du chargeur.

[96 simulations LTspice](mf55.csv) avec R92 de 10 kΩ ±1 %, sans R93, polarisation hypothétique 4,4 V, 35 mΩ dans TS et 35 mΩ dans le retour commun. Les courants imposés sont 0, +320 mA, −1,2 A et +800 mA. Le courant négatif simule une décharge. Trois facteurs de résistance 0,97 / 1 / 1,03 explorent une dérive inspirée des essais environnementaux, sans constituer une garantie de vieillissement. Vérification indépendante du point 25 °C sur chaque ligne.

|Condition|Coupure froide|Réduction au seuil typique|Suspension chaude|
|---|---:|---:|---:|
|Charge 320 mA sans dérive|2,26 à 4,53 °C|29,50 à 30,54 °C|39,37 à 41,78 °C|
|Ensemble des cas|1,30 à 5,23 °C|28,18 à 31,44 °C|37,79 à 42,81 °C|

Les 96 cas restent dans la fenêtre d’étude 0 à 45 °C, sous réserve des limites du pack. La marge minimale de 1,30 °C à froid peut disparaître avec le retard, l’autoéchauffement ou le décollement. Le constructeur indique au plus 5 s dans l’air au repos. Vérifier le retard une fois collée, le rapport cyclique de TS_BIAS, l’hystérésis et la charge réduite qui peut diminuer l’autonomie à 35 °C. Maintenir TS_IGNORE à zéro et contrôler cette valeur à chaque reconfiguration. Tester le comportement autonome en cas d’ouverture, de court-circuit ou de sonde décollée. Aucun transfert des résultats B vers AXP2101.

[Schéma B](BQ/Charge.pdf) révisé après simulation. 14 poses, ERC nul, DRC géométrique et parité nuls, 25 non-connectés sur maquette. La projection H32 T3 passe pour B de 118 poses et 54 codes à 117 poses et 52 codes. Ac avec changement de J3 seul reste à 118 et 51. La sonde fait partie du pack et n’est pas comptée deux fois. La cible de réduction reste ouverte.

## 5. Essai du chemin batterie en cours

[Le banc](packH35.cir) reprend le modèle TI adapté H18 et l’échelon radio 65 à 858 mA. Sur le premier cas terminé, source de 3,32 V, résistance totale 90 mΩ dont deux contacts à 10 mΩ et 10 mΩ de fils, les [échantillons](premier.csv) donnent SYS minimal 3,220 V et ESP minimal 3,136 V. Le courant d’entrée culmine à 1,114 A pendant la fenêtre 570 à 675 µs. Aucune conclusion de tenue continue ou de protection au court-circuit. La série complète est en cours de calcul.

[Deuxième cas complet](transitoires.csv), 180 mΩ au total dont les mêmes 30 mΩ de connectique et fils. SYS descend à 3,123 V tandis que l’ESP reste au-dessus de 3,125 V. Sur la fenêtre d’observation, le cumul sous 3,15 V atteint 51,41 µs en 336 intervalles et le plus long dure 15,63 µs. Ces valeurs comptent les intervalles entre échantillons consécutifs bas. Aucune interpolation au franchissement. Le seuil haut de [H18](../18-sys/README.md) est franchi, sans preuve de déclenchement du superviseur réel. Contrôler le rejet des impulsions répétitives à l’oscilloscope sur SYS, RESET_N et EN. Le changement de résistance dans cette paire de tests porte sur le reste de la chaîne. Il ne faut pas attribuer le creux à J3 seul.

[Mise à jour H36](../36-autonomie/essais.md) · Trois séquences du balayage initial sont exploitables. Le quatrième cas a nécessité une reprise unitaire en mode Gear.
