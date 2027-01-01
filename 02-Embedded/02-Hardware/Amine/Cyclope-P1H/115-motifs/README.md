# H115 · Choisir la force des sorties sans ajouter de passifs

**Essai conseillé.** Prioriser le profil de sortie dont la réponse mesurée approche le modèle de 65 Ω avec rampe de 4 ns et un retour commun de 1 nH ou moins. Garder PCLK à 10 MHz. Le cas à 2 nH laisse très peu de marge. Cette résistance représente le pilote interne. Aucun ajout de résistance série ni changement de schéma. Les réglages 1× à 4× de l’OV3660 restent à identifier par mesure.

[Exigences](exigences.md) · [AMDEC](AMDEC.csv) · [Bornes et motifs](bornes.csv) · [Comparaison LTspice](comparaison.txt) · [Feuille de mesure vierge](mesures.csv)

## 1. Le motif critique dépend de la force de sortie

Le banc [H114](../114-synchro/README.md) faisait commuter dix lignes avec un décalage commun. Ici chaque ligne peut rester basse, rester haute, monter ou descendre, avec son propre décalage. Le tableau donne les minima LTspice à l’entrée du TXU0104, pour 2,8 V, niveaux de 0,14 et 2,66 V, charge de 7,5 pF et rampe linéaire de 4 ns. Les motifs de contrainte peuvent dépasser les combinaisons admises par le protocole.

| Pilote simulé | Voie critique | 0 nH | 0,2 nH | 1 nH | 2 nH | 5 nH |
|---|---|---:|---:|---:|---:|---:|
| 35 Ω | VSYNC | 87,2 mV | 70,4 mV | −0,3 mV | −66,6 mV | −283,1 mV |
| 65 Ω | D3 | 137,6 mV | 131,0 mV | 96,7 mV | 53,5 mV | −96,0 mV |

Le [TXU0104, sections 5.1 et 5.3](https://www.ti.com/lit/ds/symlink/txu0104.pdf) indique 0 à 5,5 V en utilisation recommandée et −0,5 à 6,5 V en limites absolues, avec conditions de courant de protection. Pour le tri, réserver 50 mV à chaque borne avant incertitude. À 2 nH et 65 Ω il reste environ 3,5 mV après cette réserve. À 1 nH il reste 46,7 mV. L’inductance représente tout le retour commun, nappe et connecteur compris. Un plan continu sur la carte ne suffit pas à lui seul à établir cette valeur.

Sur 80 réseaux au profil 2,8 V, 40 donnent un minimum négatif et 9 descendent sous −0,5 V dans le modèle sans écrêtage. Ces calculs indiquent où mesurer. Ils ne prédisent ni le courant réel dans les protections ni une dégradation du composant.

## 2. Méthode et limites

Dans [motifs.py](motifs.py), la réponse linéaire de chaque entrée à chaque source contient le transfert de ligne et la masse commune de H103. Pour une victime donnée et un instant fixé, une source contribue par 0, I, m ou I − m. I vaut 1 sur sa propre voie et 0 ailleurs. m est la réponse normalisée à une montée. Chercher séparément chaque contribution extrême sur ±3 ns par pas de 5 ps, puis les additionner. Cette séparation est exacte sur cette grille pour des sources indépendantes dans le modèle linéaire. Le motif reconstruit est rejoué et doit reproduire la borne à 10⁻⁸ près en amplitude normalisée.

PCLK descend à 8 ns. Observation de 4 à 30 ns sur ce front isolé. Le retour des impulsions à partir de 37 ns sert à la périodisation. Deux charges, deux pilotes, cinq inductances, quatre rampes de 1 à 6 ns, trois couples tension et excursion de H114. Pour chaque ligne des [résultats](bornes.csv), 10@0.81 signifie une descente 0,81 ns après PCLK. Les valeurs 00 et 11 décrivent les lignes maintenues. Les [120 traces](ecarts.csv) de dix motifs minimaux diffèrent du [rejeu LTspice](motifsH115.log) de moins de 4,18 mV. Pas de validation des maxima par LTspice ici. Le calcul ne traite ni la diaphonie distribuée, ni les non-linéarités, ni le front de capture suivant.

Le [tri](tri.csv) suppose des excursions symétriques autour de 1,4 V. Pour un minimum normalisé −k, la tension minimale vaut VOL − k × (2,8 − 2 × VOL). La contrainte de 50 mV donne VOL ≥ (0,05 + 2,8k)/(1 + 2k). Le seuil bas exploratoire de 0,56 V limite VOL à 0,51 V. Le seuil haut de 1,92 V demande VOH ≥ 1,97 V. Ces repères proviennent de tensions de caractérisation différentes. Confirmer les seuils à la tension réelle. Ne pas chercher à relever VOL artificiellement.

## 3. Essai sur module et reproduction

Suivre [H91](../91-force/reception.csv) et vérifier le profil d’horloge [H92](../92-horloges/README.md). Pour chaque condition de température, alimentation et radio, copier mesures.csv. Saisir le registre effectivement relu en hexadécimal, les extrêmes, les plateaux défavorables et l’incertitude positive en volts au traducteur. Reporter les fronts indésirables, le nombre de trames et les erreurs. Exécuter `python3 reception.py copie.csv`. Le script contrôle les 44 lignes et retranche l’incertitude. Les codes préremplis sont attendus, à confronter à la lecture. Archiver les captures brutes et vérifier séparément les temps de H114, les niveaux côté WROOM, le courant injecté et la stabilité après reprise. Aucun essai physique disponible.

Recalcul avec NumPy et SciPy depuis ce répertoire via `python3 motifs.py` puis `python3 generer.py`. Lancer LTspice sur motifsH115.cir, placer le journal ici et passer le dossier contenant CIR et RAW à `python3 recouper.py DOSSIER`. Comparer `python3 controle.py` à verification.txt. Les tests de `python3 essais.py` utilisent uniquement des valeurs synthétiques.
