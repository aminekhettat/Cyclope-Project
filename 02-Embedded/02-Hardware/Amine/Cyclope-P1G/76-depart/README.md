# F3, F4, F7 et F8 · Amortir le signal de vie à la source

**Configuration pour banc hors tension avant raccordement.** Relier TP46 de la principale à J13 des [touches 75](../75-integration/README.md). Garder TP21 pour observer GPIO38 avant R404. Y brancher le faisceau court-circuiterait la fonction d’amortissement. La LED conserve R23. Le micrologiciel doit réserver le signal au contrôle de vie du [lot 74](../74-vigilance/README.md).

[Projet KiCad](KiCad/Marge/Principal.kicad_pro) · [Schéma, feuille F05](Principal.pdf) · [Assemblage](Cyclope-Depart.blend) · [Nomenclature des cartes](ensemble.csv)

## Pourquoi 68 Ω

L’inductance du fil et sa capacité forment un circuit oscillant. Une résistance en série réduit les pointes lors des transitions mais diminue la tension haute à cause du rappel de 2,2 kΩ. On retient la plus petite valeur testée qui respecte les critères. R404 utilise le [même article JLCPCB C25131](https://jlcpcb.com/partdetail/C25131) que R1 des touches. Le [relevé](catalogue.csv) porte uniquement sur cette référence. Le total passe à 201 positions achetées et 62 codes, hors module caméra et pack.

Le [modèle LTspice](depart76.cir) répartit 30 pF et 40, 100 ou 180 nH en six tronçons et ajoute 10 pF au récepteur. Les autres hypothèses sont une sortie de 25 Ω, 12 pF sur carte, des fronts de 2 et 5 ns, une alimentation de 3 ou 3,6 V et un décalage de masse de −200, 0 ou +200 mV. L’impulsion raccourcie à 200 ns permet d’observer les fronts. Ce banc ne mesure pas la temporisation de surveillance.

|Résistance étudiée|Minimum WDI en V|Maximum de WDI − VCC en V|Hors limites absolues|Plateaux incorrects|
|---|---:|---:|---:|---:|
|0 Ω|−2,029|+1,978|32/36|0/36|
|68 Ω|−0,193|+0,048|0/36|0/36|
|120 Ω|−0,188|−0,020|0/36|0/36|
|180 Ω|−0,183|−0,095|0/36|0/36|

[Journal](depart76.log) · [Mesures](depart.csv) · [Seuils STWD100, pages 11 et 12](https://www.st.com/resource/en/datasheet/stwd100.pdf). Niveau bas ≤ 0,3 VCC et haut ≥ 0,7 VCC. Ne jamais viser les limites absolues de −0,3 V et VCC + 0,3 V comme points de fonctionnement. Les excursions sans résistance indiquent un risque, leur amplitude dépend des diodes internes absentes du modèle. La marge calculée de 107 mV côté négatif reste à vérifier avec les tolérances, la vraie impédance GPIO et le faisceau définitif.

## Implantation et essais

La nouvelle dérivation reste sur la face avant et passe entre les plages de R26. Son retour de masse rejoint un via existant, les tracés USB sont conservés. L’empreinte locale de R404 reprend le 0402 KiCad sans les deux traits de sérigraphie afin de dégager le masque voisin. [ERC](Marge-erc.rpt), [DRC et parité](Marge-drc.rpt) sans anomalie, [16 interfaces caméra](interfaces.csv) revérifiées. Seule la valeur retenue est implantée.

Dans Blender, [72 directions par rayon](acces.csv) sur 4 mm devant TP46 restent libres jusqu’à 1 mm de rayon parmi les enveloppes des composants de la carte. À 1,2 mm, R26 gêne dix directions. Souder avant insertion dans le boîtier. La plage de 0,6 mm exige une reprise de traction indépendante. Les fils et leur maintien restent à définir.

1. Hors tension, vérifier 68 Ω entre TP21 et TP46 avant branchement du faisceau et contrôler l’absence de pont vers la masse.
2. Sur alimentation limitée, relever TP21 et WDI au récepteur référencé à sa masse, puis mesurer le décalage entre les masses. Contrôler les deux fronts et les plateaux, radio active et pendant le branchement USB.
3. Interrompre le fil puis figer le logiciel. Relever WDI, MR_N et V33 jusqu’à extinction. Brancher et retirer le chargeur sans appui et vérifier l’absence de redémarrage. Répéter après vibrations. L’essai ESD IEC du lot 02 reste distinct.

Pour reproduire, rejouer depart76.cir dans LTspice 26 puis lancer bash verifier.sh dans ce dossier avec KiCad 9, pcbnew et Blender 5. Le script variante.py régénère la carte depuis le lot 72 et écrase la copie locale. Le script de vérification ne lance pas cette reconstruction.
