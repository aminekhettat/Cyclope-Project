# 48 · Synchronisation caméra et entrées inutilisées

[Projet KiCad](KiCad/Synchro/Principal.kicad_pro) · [Interfaces](interfaces.csv) · [Nomenclature des trois cartes](ensemble.csv) · [Assemblage Blender](Cyclope-Synchro.blend)

**Décision de revue** — Conserver ce tracé pour la suite des études. HREF et VSYNC sont reliés. Deux entrées inutilisées de U302 sont raccordées à la masse. Il reste dix liaisons ouvertes sur sept réseaux. Les commandes de démarrage et le bus de configuration du capteur sont incomplets. Ne pas lancer la fabrication ni brancher le module.

## 1. Justifier chaque modification

|Fonction|Changement|Vérification|
|---|---|---|
|HREF|J2.9 vers U302.18 par CHS au dos|4,25 mm sans via, puis U302.4 et R317 vers GPIO9|
|VSYNC|J2.7 vers U302.19 par CVS sur B.Cu et In5|8,47 mm et deux vias, puis U302.3 et R316 vers GPIO10|
|Horloge sortante|CMCLK traverse In2 pour libérer les deux passages. R312 est déplacée.|7,68 mm de pistes et deux vias. Vérifier le retour de courant près des transitions.|
|Références inutilisées|Suppression de R313 et R314 de 10 kΩ, C25744. U302.9 et U302.17 à la masse.|155 positions sur la carte principale. La quantité totale de C25744 passe de 26 à 24. Aucun changement de module ESP32-S3, de capteur ou de GPIO.|
|Alimentation et bus|AVDD passe sur la face avant près de J2. Déplacement de R19 et reprise locale des bus.|[Pistes mesurées](reseaux.csv), [trajets USB](chemins.csv), [contrôle mécanique](contacts.csv)|

### Sens des voies et résistance au défaut

La [fiche TI du SN74AXC8T245, boîtier RJW, tableau 7-1](https://www.ti.com/lit/ds/symlink/sn74axc8t245.pdf) demande des niveaux définis pour les entrées inutilisées. DIR1 est relié à GND et DIR2 à V33. Quand OE_n est bas, B1 à B4 entrent côté caméra, A5 à A8 côté ESP32. B4 et A8 sont donc des entrées. Les sorties correspondantes A4 et B8 restent sans connexion.

La première vérification ERC a signalé deux avertissements pour les broches génériques bidirectionnelles mises à la masse. Le symbole local de U302 représente maintenant les seize directions imposées par le câblage, sorties à trois états comprises. [Le script](controle.py) contrôle indépendamment la direction de chaque voie, le câblage de DIR1 et DIR2 et les deux sorties inutilisées. Aucune exclusion ERC ajoutée. Revenir au symbole générique si les directions deviennent programmables.

Le [banc de direction](direction48.cir) compare un rappel de 10 kΩ, le cuivre modélisé à 20 mΩ et un joint ouvert avec rappel interne typique de 288 kΩ. En entrée, la liaison directe maintient le niveau sous 7 µV même avec une fuite de 10 kΩ vers le rail. Avec les 10 kΩ externes, il peut atteindre 1,62 V. Le cas résistif représente la fonction recherchée au lot 47, où les pistes étaient encore ouvertes.

**IN13 reste ouvert.** En cas de direction inversée avec OE actif et donnée opposée haute, 9 des 12 [cas de conflit sur cuivre](direction48.csv) dépassent la limite continue de 50 mA de TI. Le pilote résistif sans limitation surestime potentiellement le courant. Ce défaut combiné n’est pas provoqué par le fonctionnement nominal. Contrôler les straps avant d’activer OE_n, la continuité après vibrations et la consommation. Ne pas imposer un court-circuit sur une sortie active pour reproduire ce calcul.

## 2. Vérifier l’intégrité des signaux

Le [banc de synchronisation](synchro48.cir) utilise une nappe hypothétique de 10 ou 40 mm à 65 Ω, des lignes de 40 ou 60 Ω, 6 ps/mm et 1 mm équivalent par via. HREF, VSYNC et PCLK partent du capteur. XCLK part de U302. Les [320 cas](synchro48.csv) comprennent une exploration à 2,8 V. La carte alimente VIO à 1,8 V. Ne pas appliquer 2,8 V au module sans qualification.

|À 1,8 V|Creux minimal|Retard maximal à mi-niveau|Dépassements des bornes d’entrée TI|
|---|---:|---:|---:|
|HREF|−0,873 V|0,869 ns|4/32|
|VSYNC|−0,895 V|0,938 ns|5/32|
|PCLK|−0,886 V|0,933 ns|5/32|
|XCLK lot 47|−0,901 V|0,878 ns|Récepteur caméra à caractériser|
|XCLK lot 48|−0,899 V|0,908 ns|Récepteur caméra à caractériser|

Les 14 dépassements du seuil de −0,5 V en entrée TI apparaissent avec le pilote supposé de 18 Ω et les fronts de 0,5 ns. Douze concernent la nappe de 40 mm. Aucune violation de ce critère avec 42 Ω dans la grille. Les tensions absolues réelles dépendent des protections internes absentes du modèle. Mesurer sur les broches 18, 19 et 20 de U302 avec la nappe choisie. Les 22 Ω de R315 à R317 sont **après** la traduction et n’amortissent pas ce tronçon. Garder IN7 ouvert et caractériser l’impédance du pilote caméra avant tout choix d’amortissement.

## 3. Contrôler les effets sur les autres fonctions

- [128 calculs auxiliaires](auxiliaires48.csv) avec 56 mA sur AVDD, toutes les branches comptées en série pour une borne résistive prudente. La chute maximale du cuivre passe de 7,13 à 7,18 mV. La tension simulée côté J2 descend à 2,756 V. Valider le minimum du module et la stabilité du régulateur avec les capacités réelles.
- Le [modèle RC](auxiliaires48.cir) conserve les rappels externes seuls, sans accélération de U303. Avec 100 pF ajoutés, CSCL monte en 423 ns au pire et BAT_SCL en 216 ns. À 250 pF, CSCL dépasse 1 µs. Mesurer de 30 à 70 % et commencer les essais à faible débit. Le modèle ne vaut pas validation du protocole SCCB.
- [72 comparaisons USB](usb48.csv) selon les hypothèses du [lot 46](../46-configuration/README.md). L’écart maximal passe de 37,29 à 35,19 ps en A et de 60,68 à 58,88 ps en B. La dissymétrie persiste.
- [290 vias](vias.csv), dont 66 centrés sur des plages. Marge nominale de 75 µm au trou de J2.4 et 95 µm à R312.1. Confirmer le procédé [POFV JLCPCB](https://jlcpcb.com/news/free-via-in-pad-6-20-layer-pcbs-pofv) et le retour sous l’horloge. Le contrôle Blender sur enveloppes ne détecte que le contact attendu de U4 avec la réserve thermique. Il ne valide pas les contraintes de flexion de la nappe.

## 4. Reproduire

[ERC](Synchro-erc.rpt), [DRC et parité](Synchro-drc.rpt) sous KiCad 9.0.8 donnent zéro erreur de schéma, zéro violation géométrique et zéro écart de parité. Les ouvertures sont BAT, INT_N, CPWDN, CRST, PWDN, RESET_ESP et SIO_D. Depuis ce dossier, reconstruire sur copie temporaire puis vérifier le projet archivé.

```bash
d=$(mktemp -d)
bash verifier.sh "$d"
python3 controle.py
python3 mesurer.py
python3 chemins.py
python3 enveloppes.py
blender -b ../24-detrompage/Cyclope-Verrou.blend --python-exit-code 1 --python assemblage.py
```

Calculer les quatre .cir avec LTspice en mode batch et lancer python3 essais.py. Lors d’une reprise du routage, actualiser les longueurs des modèles à partir des mesures KiCad.
