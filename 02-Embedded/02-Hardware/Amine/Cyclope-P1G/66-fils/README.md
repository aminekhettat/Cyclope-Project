# F5, F6 et F7 · Couper la caméra quand un fil de sonde se rompt

**Choix de banc** — Placer les deux comparateurs doubles sur la carte du verrou. Coller une carte passive de 10 × 10 mm contre chaque paroi. Le lot 65 nécessitait six fils et une ligne de défaut dont la rupture rendait la protection muette. Ici quatre fils forment deux boucles de mesure. Chaque ouverture simple a interdit ou interrompu la marche en simulation à sec. Une fuite, un contact croisé ou un décollement peuvent encore masquer le défaut. La limite thermique du [lot 65](../65-tempe/README.md) demeure.

[Verrou KiCad](KiCad/Protege.kicad_pro) · [Schéma du verrou](Verrou.pdf) · [Sonde KiCad](Sonde/KiCad/Sonde.kicad_pro) · [Schéma de sonde](Sonde/Sonde.pdf) · [Assemblage](Cyclope-Fils.blend) · [Nomenclature groupée](ensemble.csv)

![Vue intérieure du côté positif Y. Verrou à gauche, carte principale à droite, fils de la face A en orange et de la face B en bleu.](integration.png)

## Montage

|Carte passive|Fil de mesure J1|Retour dédié J2|Longueurs d’axe CAO en mm|
|---|---|---|---|
|A, côté couvercle|J2 du verrou, marquage A|J3, marquage G|56,30 et 60,20|
|B, côté corps|J4 du verrou, marquage B|J5, marquage G|28,48 et 32,15|

Les [longueurs](faisceau.csv) excluent dénudage, mou de service, tolérances, maintien et rayon de courbure garanti. Les deux retours se rejoignent sur le verrou uniquement. La cloison interne reçoit deux encoches. La coque extérieure reste intacte. Les axes nominaux ont été testés dans Blender avec des diamètres enveloppes de 0,36 et 0,56 mm. Pas d’intersection de surface détectée hors terminaisons prévues. La fermeture avec le faisceau solidaire du couvercle, le passage du faisceau principal J1, les rayons réels, la fatigue, la retenue et l’étanchéité restent à vérifier. Les courbes de rendu indiquent un volume à réserver.

## Comprendre l’arrêt

Chaque [CTN Murata C71280](https://jlcpcb.com/partdetail/C71280) est reliée à la masse par son propre retour. Une résistance de 100 kΩ relie son signal à AON, la tension permanente de 2,8 V. À 25 °C le signal nominal vaut 1,4 V. L’ouverture de l’un des deux fils le fait monter vers 2,8 V. Un court-circuit ou une température élevée le fait descendre.

Les seuils nominaux de 1,01 et 2,50 V viennent de la chaîne 20, 100 et 68 kΩ. Les quatre sorties à drain ouvert des [LM393LV, section 6.3](https://www.ti.com/lit/ds/symlink/lm393lv.pdf) se rejoignent sur MR_N. La fiche autorise une tension de rappel indépendante de l’alimentation du comparateur. R25 de 10 kΩ vers SYS s’ajoute au rappel interne du [TPS3808](https://www.ti.com/lit/ds/symlink/tps3808.pdf). À 4,4 V avec 70 kΩ internes, cela représente environ 0,50 mA en défaut franc. Vérifier également l’effort demandé au transistor d’arrêt Q401 de la carte principale. Le chargeur peut rester actif quand le verrou coupe EN.

## Lire les preuves

Le [banc de verrouillage](fils66.cir) fait varier le moment du défaut, six combinaisons de temps et seuils, et seize scénarios. Il reprend les bascules et la séquence USB du lot 21. Les 288 lignes sont des calculs de commande, sans modèle interne complet des circuits. L’état final est le maximum de EN de 4,56 à 5,5 s. Les seuils de tri du banc sont 0,1 et 1,8 V.

|Scénarios|Résultat du [journal extrait](fils.csv)|
|---|---|
|0 · État normal|18 démarrages volontaires maintenus|
|1 à 4 · Ouverture de chaque conducteur puis reconnexion|72 inhibitions ou arrêts, aucun redémarrage final observé|
|5 à 8 · Sonde court-circuitée ou résistance réduite à 50 kΩ|72 inhibitions ou arrêts|
|9 à 12 · Signaux pontés, fuite de 100 kΩ vers AON, résistance série de 10 kΩ, sortie du comparateur A isolée|72 absences d’arrêt malgré la surchauffe simulée|
|13 et 14 · R25 ouverte ou fuite de 1 kΩ de SYS vers MR_N|36 inhibitions ou arrêts|
|15 · Fuite de 100 Ω de SYS vers MR_N|18 cas sans arrêt dans le modèle. Niveau logique non garanti|

Le [banc de détection](delai66.cir) mesure le temps cumulé où MR_N reste au-dessus de 0,3 × SYS durant les 580 premières microsecondes de rupture. Sur [144 cas](delai.csv), le pire temps atteint 156 µs à sec et 314 µs avec 1 MΩ vers la masse. À 470 kΩ, les 48 ouvertures restent masquées. La fuite forme un diviseur qui plafonne le signal à environ 82 % de AON, sous le seuil haut de 89 %. Le modèle ne comprend pas le temps de propagation réel. Tester les coupures intermittentes sous vibrations.

Les [96 balayages](seuil.csv) de [température](seuil66.cir) donnent 36,24 à 38,54 °C à sec, 38,40 à 40,73 °C avec 1 MΩ vers AON, 52,64 à 55,28 °C avec 100 kΩ. La loi B est extrapolée au-delà de 50 °C. Ces seuils électriques ne garantissent pas la température de la peau. Les risques M1, MC1, E1 et IN25 à IN27 restent ouverts.

## Contrôler le routage et reproduire

Le [contrôle](controle.py) compare les 112 connexions de la carte 24 aux 158 du verrou 66 et les coordonnées des anciennes pastilles à 1 nm près. Le contour reste à 41 × 20 × 0,8 mm sur quatre couches. Le nouveau routage passe de 59 à 88 vias et de 503,92 à 554,48 mm de pistes. Pistes et espacements de 0,16 mm, vias de 0,50 mm percés à 0,30 mm. Les plans internes sont GND et AON. Les deux projets KiCad donnent zéro erreur ERC, DRC, parité ou liaison manquante. Les petites cartes de sonde requièrent une revue de mise en panneau et de fixation.

La [liste groupée](ensemble.csv) reprend la base du lot 64 et les références du [relevé JLCPCB](../65-tempe/catalogue.csv). Elle contient 194 positions codées et 60 références distinctes. Les préfixes historiques 14V désignent les pièces conservées sur le verrou, 66V ses ajouts, 66A et 66B les sondes. Les faisceaux et la résine restent à définir. Aucun composant de calcul ou de prise de vue ne change.

Relancer les trois fichiers .cir dans LTspice puis bash verifier.sh depuis ce répertoire avec pcbnew, NumPy et Blender. Le script recharge les segments du [routage](liaisons.txt) sur une grille de 50 µm et reconstruit les deux cartes. Utiliser vue.py dans le fichier Blender pour reproduire la vue.

Sur émulateur et mannequin, ouvrir tour à tour chaque fil avant appui, pendant appui et après démarrage. Restaurer la liaison, commuter l’USB et vérifier ARM, MR_N, EN et le 3,3 V sans nouvel appui, puis demander une marche volontaire. Répéter avec des résistances parasites connues entre fils et vers chaque rail. Croiser la température de paroi avec celle de la CTN après vieillissement et vibration. Exiger une cause mesurée pour toute perte de coupure avant de poursuivre vers un essai porté.
