# H344 · Mise en route, V33 et supervision de H333

**Question.** Les marges du pont de retour et du superviseur restent-elles positives après correction du cuivre et le WROOM peut-il subir une baisse de tension au front radio ?

1. [Réponse de la ligne](demarrage.py). Une rampe de 400 µs est imposée à U3. Le palier bas de 3,094 V sert au stress thermique de H334. Ceux de 3,2 et 3,3 V encadrent des régimes distincts. La liaison utilise les résistances différentielles de H227 et H333, 25 à 100 nH comme sensibilités autour du [témoin H271](../271-banc/README.md), puis les 10,3 µF nominaux des quatre capacités du module avec 25 à 100 % de capacité et 20 mΩ d’ESR agrégée. La branche WROOM reçoit les rampes synthétiques de 95 à 355 mA du témoin. Le calcul propage les deux états électriques par modes propres et vérifie chaque extrémité de rampe par exponentielle matricielle. Les pas de lecture sont de 10 et 5 ns. Aucune régulation active de U3 ni oscillation de découpage n’est incluse. Les dates de charge imposées sont une sollicitation de banc. Un appareil réel doit encore maintenir le reset à ces dates.
2. [Brochage](extraire.py). Les contacts de huit réseaux sont comparés à H154. Les voisins de PG_MR et ESP_EN sont recalculés. Le modèle RC de H257 est réutilisé uniquement après vérification de la correspondance des entrées et de l’empreinte du circuit. La capacité mutuelle est un paramètre et reste à extraire ou mesurer.
3. [Pont de retour](boucle.py). Quatre matrices spécifiques ajoutent les contacts de R9, R10, AGND, U56, U81 et U301 sur le cuivre de H333. Les 16 combinaisons par point reproduisent les dispersions de [H272](../272-feedback/README.md). La colonne Precision à zéro correspond au pont implanté. La colonne à un évalue une substitution hypothétique. Les régimes PWM imposés ne démontrent ni le premier cycle ni le fonctionnement en économie d’énergie.

Exécuter `bash recalcul.sh` sous jetable.py à priorité basse avec les dépendances de H334, dans une copie sans résultats pour régénérer les quatre matrices.

## Comportement de la ligne

Les [54 cas](Demarrage.csv) couvrent deux cartes, trois tensions imposées, trois inductances et trois fractions de capacité. Pour 3,094 V, 49,98 nH et 50 % de capacité, le WROOM atteint 3 V en 388,48 µs sur H333. Son minimum au front de charge est de 3,04833 V contre 3,05022 V sur H227. À 100 nH et 25 % de capacité, la réserve tombe à 26,18 mV sur H333. La tension de source de 3,094 V, utile pour éprouver la ligne, ne permet pas de garantir la libération d’un superviseur dont le seuil peut atteindre 3,15 V. Ce résultat exclut une validation sur la seule tension de U4.

## Conditions de sortie du reset

Les [contacts de H333](Broches.csv) conservent le câblage de [H257](../257-reset/README.md). U3 et U56 peuvent maintenir PG_MR bas. Si U56 est la dernière condition, les délais de 12 à 28 ms puis de 140 à 560 ms de U81 conduisent à un maintien de 152 à 588 ms, hors temps de propagation. Toute condition retombée doit faire reprendre la qualification. Ne pas déclencher la capture sur le seul signal PG.

Les [voisinages](Voisins.csv) indiquent 5,885 mm de PG_MR à moins de 0,30 mm de CLR2_N et 1,201 mm près de RUN. Le [rejeu analytique](Couplage.csv) retrouve les résultats LTspice du [circuit de référence](../257-reset/Reset.txt) à 0,12 µV près. Avec 48 combinaisons de capacités et fronts imposés, huit passent sous le repère logique haut, pendant 67,59 ns au maximum. Le repère bas reste à plus de 1 V du minimum. Ce passage dans la zone indéterminée ne prouve pas un reset. Mesurer PG_MR, ESP_EN, V33 près de U81 et les sorties de U301 lors de la mise en route et des défauts de charge. La temporisation matérielle ne prouve pas à elle seule l’absence de réveil fonctionnel par USB.

## Régime établi

La [synthèse du pont](ResumeJ.csv) couvre 85 points sur les deux maillages et deux précisions de R9, soit [340 résultats](PlagesJ.csv) et 5 440 combinaisons de dispersion. Avec le pont implanté, le modèle PWM fin donne 3,199 à 3,447 V en sortie de U3. La garde minimale de U81 vaut 48,74 mV face à son seuil haut. Pour U4, les marges basse et haute atteignent 157,12 et 185,59 mV dans ce modèle statique. Seuls 45 points passent tous les filtres de tension de H334. Le passage hypothétique à une R9 plus précise porterait la garde de U81 à 82,57 mV sans résoudre la rupture du retour constatée en [H337](../337-coupures/README.md).

Les [contacts supplémentaires](ContactsJ.csv) du modèle de supervision rendent les pastilles de mesure équipotentielles. Le retour radio passe ainsi de 14,459 mΩ en H334 à 13,702 mΩ sur le même maillage à 20 °C, un écart de modélisation de 0,32 mV à 355 mA et 70 °C déjà observé en H272. Conserver les résistances H334 pour la comparaison dynamique. Ne pas additionner les marges de régimes différents.

[Journal](ChargeCPU.csv) · [AMDEC](AMDEC.csv).
