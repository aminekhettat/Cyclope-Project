# H102 · Effet du retour commun des onze sorties vidéo

**Décision.** Comparer les quatre réglages de force du pilote [H91](../91-force/README.md) avec la nappe verrouillée, en commençant par la référence 4×. Conserver le découplage local et la masse continue. Aucune résistance série supplémentaire retenue à ce stade. Une réduction de PCLK seule ne rétablit pas les marges. La liaison directe reste un témoin avant routage.

[Essais à effectuer](reception.csv) · [Détail des deux fronts](fronts.csv) · [Contrôle à 5 ps](fin.csv) · [Sensibilité](sensibilite.csv) · [AMDEC](AMDEC.csv)

## 1. Interaction entre les sorties

Le banc [H85](../85-ov3660/README.md) traitait les voies séparément. Ici huit bits passent de 00 à FF puis reviennent à 00 sur deux fronts descendants successifs de PCLK. HREF reste haut et VSYNC bas. Le récepteur est supposé lire sur les fronts montants. Vérifier la polarité et les motifs réellement émis. Le modèle ne présume pas que ce motif apparaisse dans chaque trame JPEG.

Chaque ligne sans pertes reprend le délai de nappe de 126 ps et les longueurs témoins H65 à 6 ps/mm. Impédance 55 Ω, charge 10 pF par ligne. Les onze générateurs partagent une référence locale reliée à la masse du WROOM par 40 mΩ et une inductance résiduelle commune. Cette dernière représente la partie commune aux retours au-delà des lignes idéales. Elle ne s’ajoute pas automatiquement aux inductances de H64. Les valeurs sont des hypothèses, sans extraction électromagnétique ni mesure du module. La source locale rigide à 2,8 V fournit des niveaux de 0,14 et 2,66 V. La résistance de sortie vaut 35 ou 65 Ω. Aucun de ces réglages ne correspond encore à une valeur garantie du registre 0x302C.

## 2. Lecture à 24 MHz et rampe de 1 ns

Les seuils enveloppes H85 sont 0,7735 et 2,59875 V. Pour chaque front, on teste 21 seuils uniformément espacés sur PCLK. La fenêtre encadre les instants de passage avec 30 ps de garde de chaque côté. Le minimum des dix autres signaux sur les deux fenêtres donne la marge de capture. Le minimum HREF sur les 82 ns inclut aussi les instants où le récepteur ne lit pas.

| Retour commun | HREF sur toute la trace à 35 Ω | Capture à 35 Ω | Capture à 65 Ω |
|---|---:|---:|---:|
|0 nH|+53,2 mV|+60,0 mV|+60,6 mV|
|0,2 nH|+1,0 mV|+53,1 mV|+57,3 mV|
|1 nH|−244,7 mV|+26,0 mV|+43,2 mV|
|2 nH|−466,5 mV|−1,3 mV|+27,3 mV|
|5 nH|−801,8 mV|−54,0 mV|−4,3 mV|

À 35 Ω et 5 nH, un des 21 seuils voit trois montées au lieu de deux. Le recroisement concerne la borne basse, ce qui ne suffit pas à démontrer une fausse horloge interne. Les excursions brutes atteignent environ −0,74 et 3,64 V dans le modèle sans écrêtage. Vérifier les protections et courants d’injection au banc. Les seuils de comparaison 0,8 et 2 V de la colonne TTL améliorent la lecture mais conservent une anomalie d’horloge sur ce même cas. Le calcul conserve 10 pF et exclut le délai et la sortie de tout traducteur réel.

Les colonnes avant et après donnent les intervalles disponibles sur la trace, avec 50 ps de garde. Zéro indique une fenêtre invalide ou un nombre de fronts anormal. Les intervalles sont tronqués en fin de trace. Déduire la gigue, le décalage d’émission et les contraintes de capture réelles avant toute conclusion de timing.

## 3. Cadence ou vitesse de front

[Calcul spectral](cadence.csv) à tension nominale et excursion de 5 à 95 %. Le tri exige une marge positive ou nulle aux fronts utiles et deux montées par seuil. La durée de rampe indiquée est celle du générateur de 0 à 100 % de son excursion, distincte du temps 10–90 % reçu.

|Rampe|10 MHz, cas retenus sur 10|Pire marge|24 MHz, cas retenus sur 10|Pire marge|
|---|---:|---:|---:|---:|
|0,6 ns|7|−66,8 mV|7|−70,4 mV|
|1 ns|7|−50,4 mV|7|−54,0 mV|
|2 ns|9|−9,2 mV|9|−13,0 mV|
|4 ns|10|+26,0 mV|10|+24,5 mV|

Une rampe de 4 ns ne suffit pas à garantir la réserve d’étude de 50 mV. De plus à DOVDD local de 2,70 V et VOH de 95 %, le niveau statique de 2,565 V est déjà sous le seuil haut. La sensibilité par changement d’amplitude vérifie séparément une fenêtre fixe de 4 ns après la commande montante et le plateau PCLK entre 4 et 6 ns, sans recalcul des instants réels de franchissement. Aucun de ces résultats ne clôt les risques de H99 ni les retours hors tension.

## 4. Contrôles et reproduction

Deux simulations LTspice 26.2.1 aux pas maximaux de 10 et 5 ps donnent moins de 0,008 mV d’écart sur la marge de capture. Le [contrôle fréquentiel](ecarts.csv) résout chaque ligne par matrice ABCD, calcule la tension commune par la loi des nœuds puis reconstruit les traces par transformée inverse sur une grille de 2 ps. Écart absolu maximal de 2,52 mV sur les 120 formes. Pour la marge de capture, les deux méthodes diffèrent de moins de 0,12 mV à 24 MHz et 1 ns. Le cas à −1,3 mV reste trop proche de zéro pour prédire la carte. La variation de tension des rails, les diodes de protection, la diaphonie directe et les non-linéarités des sorties ne sont pas modélisées.

Lancer commun.py puis les deux fichiers cir sous LTspice au format RAW binaire standard. Avec Python 3 et NumPy, exécuter mesures.py DOSSIER_RAW --fin puis spectral.py DOSSIER_RAW et cadence.py en redirigeant la sortie de ce dernier vers synthese.txt. Le contrôle des tables archivées par controle.py utilise uniquement Python 3. L’essai auxiliaire rejouer.py sous ngspice 45.2 progresse à pas très faibles vers 4,216 ns. Il reste exclu des résultats et ne fait pas partie de la procédure de reproduction recommandée.
