# F2, F3 et F9 · Première comparaison de routage quatre couches

**Décision** — poursuivre sur le profil fin pour chercher une meilleure distribution de BAT. Les deux cartes restent impropres à la fabrication. L’ERC et la parité sont satisfaits. Le DRC global échoue pour connexions manquantes.

|Essai|Largeur minimale et isolement nominal|Liaisons manquantes|Vias totaux|Autres violations DRC|
|---|---|---:|---:|---:|
|[Conversion seule](../29-conversion/README.md)|0,13 et 0,15 mm|349|11|0|
|[Base](KiCad/base/Principal.kicad_pro)|0,13 et 0,15 mm|[133](base-drc.rpt)|147|0|
|[Fin](KiCad/fin/Principal.kicad_pro)|0,11 et 0,11 mm|[115](fin-drc.rpt)|150|0|

[Inventaire par réseau](reseaux.csv) · [Contrôle des perçages](vias.csv) · [Chemins mesurés](chemins.csv) · [ERC de base](base-erc.rpt) · [ERC fin](fin-erc.rpt)

## Ce que change le placement

Les passifs alignés devant U301 et U302 fermaient les passages entre J2 et les traducteurs. Les condensateurs de découplage restent proches de leurs circuits. Plusieurs résistances et points de mesure ont été déplacés pour ménager des passages, y compris les sondes d’accès à la maintenance. Revoir particulièrement R26, R301, R303, R312 et les dérivations qu’elles imposent. L’ESP32-S3 et les connecteurs principaux gardent leur position.

Le calcul sur grille de 50 µm conserve le cuivre du convertisseur. Il recherche des trajets à 45° sur les faces externes en pénalisant changements de direction et vias. Le plan de référence reste en In1 et V33 en In2. Les deux faces externes reçoivent des zones GND avec suppression des îlots isolés. Les chemins grossièrement estimés par le moteur sont relus dans KiCad après remplissage. Le nombre d’ouvertures à retenir est celui de KiCad. Le profil fin laisse notamment six liaisons de masse, huit de V33 et six de VIO ouvertes. Le bus caméra reste incomplet sur D3, D5 à D7, Y4, Y7, Y8 et PCLK. Aucune mise sous tension possible.

Les [capacités JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities/) indiquent 0,09 mm de piste et d’isolement sur multicouche 1 oz. Ne pas transposer ces valeurs au cuivre 2 oz. Les pistes de signal du profil fin ont une marge nominale de 0,02 mm par rapport à cette limite. Les vias restent à 0,40 mm avec perçage de 0,20 mm. Un supplément tarifaire est possible sous 0,45 mm de diamètre. Contrôler l’empilage, le coût et l’impédance avec le fabricant. La distance minimale calculée du bord des perçages de vias aux boîtes des plages numérotées est de 0,15 mm.

## F2 · La longueur des branches et la chute dans le trajet utile

Le [modèle BAT](bat30.cir) suit le chemin de J3.1 à U101.2. Les autres branches, vers la jauge et les sondes notamment, sont comptées dans reseaux.csv et exclues de ce chemin. Le modèle additionne les résistances des segments et de quatre fûts de via traversant 1 mm, avec 18 µm de métallisation supposée. Les 72 cas combinent 20 ou 70 °C de cuivre imposé, 25 ou 35 µm de cuivre, trois facteurs de largeur et des appels de 0,5 à 1,5 A.

|Profil|Axes de pistes|Cuivre seul à 35 µm, 20 °C|Chute maximale du trajet|Pertes maximales du trajet|
|---|---:|---:|---:|---:|
|Base|57,59 mm|118,20 mΩ|382 mV|573 mW|
|Fin|41,48 mm|85,14 mΩ|278 mV|418 mW|

[Mesures LTspice](bat30.csv). Les chiffres représentent une sollicitation de dimensionnement, sans régulation ni retour de masse modélisé. La source vaut 3,5 V avec résistance interne hypothétique de 220 mΩ. La tension minimale calculée à U101 tombe à 2,89 V sur le profil fin. Élargir le chemin BAT et réduire ses changements de couche en priorité. La chute moindre provient surtout du trajet plus court. Les segments de BAT font 0,24 mm sur les deux cartes.

## F9 · Vérification exploratoire de la paire USB

Le [banc de transmission](usb30.cir) reprend les longueurs extraites dans chaque sens d’insertion et la terminaison exploratoire du lot 16. Les [72 simulations](usb30.csv) donnent les pires écarts entre franchissements du seuil de 0,825 V. Sur base, 113 et 127 ps pour A et B. Sur fin, 20 et 55 ps. La variante fine évite deux vias côté DM entre la résistance et l’ESP. Les deux pistes amont changent de face une fois chacune.

Ces essais ne prouvent ni l’impédance différentielle, ni la qualité du chemin de retour, ni l’immunité IEC. Les segments sont routés individuellement. Les branches vers les protections et les contacts réversibles, le couplage et la transition entre références ne sont pas modélisés intégralement. Reprendre la paire en routage contraint après correction de l’alimentation.

## Reproduire et examiner

Depuis ce dossier, lancer `bash rejouer.sh /tmp/cyclope30` dans un dossier de sortie neuf avec KiCad 9.0.8, pcbnew, Python 3 et g++ C++20. Les fichiers base.txt et fin.txt gardent les segments et vias proposés, sur grille relative à X 79 mm et Y 63 mm. Les lignes commençant par # indiquent des recherches infructueuses avant remplissage des plans. La liste de KiCad est prioritaire. Les variantes sont archivées sous KiCad/base et KiCad/fin. Pour contrôler le cuivre archivé, lancer `python3 mesurer.py` avec Shapely puis les deux circuits dans LTspice 26.2.1 en mode batch et `python3 simulations.py`. Le modèle de batterie suppose quatre vias et le banc USB reprend le nombre de transitions de ces révisions. Recompter les transitions à chaque modification.
