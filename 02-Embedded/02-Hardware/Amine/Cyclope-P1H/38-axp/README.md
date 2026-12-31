# H38 · Option de façade à trois couleurs

**Décision d’étude.** Conserver la LED simple comme référence. Le montage RGB permet une indication autonome de charge sous condition de profil usine et de visibilité. Aucun conducteur ne relie le rouge au GPIO. Vérifier les fuites réelles, les défauts de soudure entre puces et l’extinction optique avant adoption.

[Schéma](Signal.pdf) · [Nomenclature](nomenclature.csv) · [Catalogue](catalogue.csv) · [Essais](rgb.csv) · [Rouge résiduel](rouge.csv)

## Utilisation

Le rouge est câblé entre SYS et CHGLED (broche 1) avec 2,2 kΩ. Exiger le type A au premier branchement, y compris carte vierge. D’après [X-Powers, tableau 6-4 et REG69](https://datasheet.lcsc.com/datasheet/pdf/4f32bb3c83a61e426b4e09c536b24324.pdf), le rouge fixe indique la charge, les clignotements à 1 ou 4 Hz signalent des anomalies. Une extinction peut signifier fin de charge **ou** condition de charge absente. Le type B change les indications. Contrôler le profil eFuse et la terminaison sur courant batterie. Aucune écriture de l’ESP à l’insertion USB.

Sur le 3,3 V commuté, GPIO40 au niveau haut allume le vert, au niveau bas le bleu. Au repos demander une entrée haute impédance sans rappel. Proposer une impulsion verte de 50 ms toutes les 5 s en marche, une bleue par action, deux pour batterie faible, trois pour défaut système. Priorité au défaut. Maintenir le retour vocal ou tactile. Les indications peuvent se superposer au rouge pendant la charge. L’arrêt avec ESP hors tension laisse uniquement le diagnostic du chargeur.

## Justification et limites

- [EKINGLUX C375568](https://datasheet.lcsc.com/datasheet/pdf/323672f03f054f835bebd19d7c8d749c.pdf), dessin p. 4, six contacts indépendants, 1,6 × 1,6 × 0,6 mm. Confirmer le suffixe A01 sur lot. C601685 coûte plus cher et monte à 3,6 V à 20 mA. Les deux nécessitent une mesure à faible courant derrière la fenêtre étanche près de la lentille, y compris le voile sur image.
- LTspice, 60 combinaisons dans rgbH38 et 27 dans rougeH38. Modèles de diodes ajustés à 20 mA, n = 2, résistance 5 Ω et 15 pF supposés. GPIO 50 Ω et CHGLED 30 Ω hypothétiques. Le tableau des rails dans rgbH38 les fait varier ensemble. rougeH38 croise indépendamment SYS, tension et résistance de rappel supposées du PMIC. Aucun macromodèle fabricant validé pour ces sorties.
- Vert et bleu commandés de 168 à 977 µA avec 1 kΩ contre 124 à 676 µA avec 1,5 kΩ. Retenir 1 kΩ pour l’essai, code déjà présent, surcoût énergétique du vert inférieur à 0,020 mAh en deux heures au rythme proposé. Sans rappel, moins de 9 nA au repos dans les cas sains. Avec 45 kΩ internes, jusqu’à 26,3 µA. Le court-circuit de GPIO40 au rail par 1 Ω atteint 70,4 mA en commande basse. Risque destructif, tester le réseau avant alimentation et isoler TP21 des outillages actifs.
- Rouge commandé de 465 à 1 462 µA. Jusqu’à 128,2 µA résiduels si SYS atteint 4,8 V et le rappel interne revient à 1,8 V via 10 kΩ. Ce cas exploratoire impose la mesure de la polarisation réelle et du retour vers le LDO. Vérifier charge complète, reprise, absence batterie et retrait USB. Le courant de LED est fourni par SYS.
- Par rapport à Ac de H37, remplacer D9 et R23, ajouter R381 et R382. Projection 120 poses et 50 codes, supplément de 0,0160 à 0,0287 USD à bornes homologues et 5,14 mm² de rectangles cumulés. Aucun changement de la carte.

## Reproduction

Exécuter les deux .cir en mode batch LTspice puis python3 controle.py, python3 schema.py et python3 placement.py sous KiCad 9. La projection temporaire du bloc seul sur 42 × 19 mm utilise quatre couches, trois résistances 0402 et une LED spécifique à six contacts. ERC nul, 17 broches vérifiées avec J0 virtuel, parité sans erreur. DRC géométrique nul à 0,15 et 0,20 mm. Les quatre connexions internes restent à router, code DRC 5 attendu. Empreinte provisoire sans modèle 3D. Aucune validation d’intégration mécanique ni de fabrication.
