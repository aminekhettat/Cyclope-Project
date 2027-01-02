# H245 · Comparaison CEM sur copies de H227

**Essais de conception uniquement. Fabrication bloquée.** [H227](../227-sda/Liaisons/Cyclope.kicad_pro) reste la référence. Comparer à charges identiques évite de confondre réduction du courant et amélioration du routage.

## V1 · Deux condensateurs rapprochés, nomenclature constante

[Carte remplie](V1.kicad_pcb) et [rapport KiCad](test-reports/V1/reference.json). C7 se rapproche de U3 sans déplacer L1. C18 se rapproche de J2. Le premier essai de repérage de C7 touchait le marquage de U3. Le [rapport pilote](test-reports/pilote/C7.json) est conservé. Après repositionnement du texte, 96 violations projet, zéro ouverture, zéro écart de parité et zéro ERC. Aucun seuil modifié.

| Boucle | Aller + retour H227 → V1 en mm | Aire vectorielle en mm² | L de branche en nH | L de banque en nH |
|---|---:|---:|---:|---:|
| Entrée C7 | 7,258 → 6,553 | 5,557 → 4,840 | 5,106 → 4,612 | 5,326 → 4,869 |
| Cœur C18 | 26,353 → 26,145 | 24,925 → 24,876 | 17,641 → 17,539 | 12,829 → 12,789 |

[Aire](Geometrie.csv) calculée par la norme de la demi-somme des produits vectoriels des sommets successifs des chemins fermés H233. Les portions opposées peuvent se compenser. Les chemins de retour du plan restent des approximations. La réduction sur C18 est trop faible pour conclure compte tenu du choix du retour et des dix transitions qui subsistent.

[Calcul résistif](Comparaison.csv) avec matrices H232, remplissage recalculé et 200 ms de capture avec émission à 70 °C. VSYS gagne 0,351 mV en J et 0,346 mV en P. Le gain moyen des réseaux est de 0,017 et 0,016 mW. LX reste à 4,937 mΩ. La dégradation calculée de 0,022 µV sur IO et DVDD est sous la résolution utile du maillage. La garde caméra [H236](../236-marge-io/README.md) reste ouverte.

## Modèle de comparaison

Exécuter suite.sh dans un dossier de travail isolé par jetable.py, puis python3 cpu.py spectre python3 spectre.py. Le script reprend les matrices mutuelles de H233, impose le courant total et propage exactement le système linéaire par exponentielle matricielle sur 200 intervalles par front. Les 56 pics de contrôle avec mutuelles sur H227 et V1 concordent à moins de 0,000001 mV avec les résultats H233 et leur rejeu. L’énergie ESR est intégrée pendant le front seul.

[Impulsions](Impulsions.csv) et [spectres](Spectre.csv) couvrent 25, 50 et 100 % de capacité effective, ESR de 5, 20 ou 50 mΩ et ESL de 0,25, 0,5 ou 1 nH, un facteur à la fois autour de 20 mΩ et 0,5 nH. Ces scénarios remplacent provisoirement les courbes de polarisation, de température et de dispersion manquantes. La grille de 4 501 fréquences de 10 kHz à 300 MHz sert à détecter les antirésonances. Zpic désigne le plus élevé des maxima locaux intérieurs. Zéro indique leur absence. L’impédance est celle des branches parallèles couplées vues au port de charge. Les modèles ignorent la réponse active, la nappe, les effets distribués et les couplages entre banques. Les pics constituent des essais de sensibilité, sans valeur de mesure CEM ni de prédiction absolue à la broche.
