# H281 · Courant de la liaison radio et partage du cuivre

[H282](../282-partage/README.md) place C10 et C11 après le via commun. Leurs courants de recharge modifient fortement le pic de ce via.

**La pointe du WROOM ne dimensionne pas seule le départ de U3.** Dans le modèle concentré, un trou commun peut porter 495 mA quand la liaison radio atteint 375 mA. Le chiffre de 495 mA suppose que les 120 mA supplémentaires passent par le même départ vers D481. Le placement physique des condensateurs et leur courant de recharge peuvent encore changer cette valeur. Aucune suppression de via justifiée.

## Fenêtre de 600 à 603 µs

La [trace LTspice corrigée H271](../271-banc/RetourH227.cir) impose une montée radio de 95 à 355 mA en 100 ns avec une charge auxiliaire de 100 à 120 mA. La reconstruction de [H279](../279-dynamique/README.md) atteint 375,44 mA et reste 1,172 µs au-dessus de 355 mA dans la fenêtre. Elle donne 314,745 mA efficaces. Les valeurs sont strictement limitées à cet intervalle. Entre 550 et 600 µs, on observe 79,04 mA efficaces et 150,30 mA de crête.

| Hypothèse et chemin radio | Passage de H232 | Filtre interne +10 K | Écart face au courant efficace de la fenêtre | Élévation adiabatique sur 3 µs |
|---|---:|---:|---:|---:|
| J aller | 5 mil² | 240 mA | −74,74 mA | 0,171 mK |
| J retour | 6 mil² | 264 mA | −50,74 mA | 0,119 mK |
| P aller ou retour | 6 mil² | 264 mA | −50,74 mA | 0,119 mK |

Les [passages](Passages.csv) proviennent de la continuité géométrique de [H232](../232-courant/Passages.csv). Le filtre de section IPC-2152 repris de H156 n’est applicable à la valeur efficace de cette fenêtre qu’en imaginant sa répétition sans interruption. Une impulsion isolée aussi courte ne produit pas ce régime permanent. Le calcul adiabatique suppose une section uniforme traversée par le courant radio seul. Conserver le profil de service long et le test soutenu de [H232](../232-courant/README.md). Ni la température réelle ni une marge au pire cas ne sont établies.

## Partage de la source et du retour

Les [pics de chute de boucle](Boucle.csv) sont calculés au même instant pour les deux sens. J et P reprennent les sections de sensibilité H232 à 70 °C. La forme de courant est celle du banc J pour les deux. L’hypothèse P à 30 µm internes de calcul est distincte du profil Druid à 0,5 oz interne. Les minima finis restent à confirmer.

| Position de la charge auxiliaire | Cuivre | Aller | Retour | Boucle | Puissance moyenne V33 et GND |
|---|---|---:|---:|---:|---:|
| Locale à U3 | J | 36,68 mV | 0,34 mV | 37,02 mV | 12,05 mW |
| Chemin du cœur | J | 47,85 mV | 2,33 mV | 50,18 mV | 21,94 mW |
| Chemin du cœur | P | 26,34 mV | 1,85 mV | 28,19 mV | 12,89 mW |

La tension de retour tient compte de la contribution signée du courant d’entrée entre U3.8 et U1.41. La [puissance](Pertes.csv) inclut la dissipation de cette portion de masse et les termes croisés. Ne pas l’ajouter aux pertes déjà calculées sur les mêmes conducteurs. Les chemins U95, U96 et U97 reçoivent alternativement toute la charge auxiliaire pour tester la sensibilité de la distribution. Ces répartitions fictives ne spécifient aucun courant admissible pour ces composants.

Le [tableau des tubes](Tubes.csv) distingue le tronçon le plus chargé en valeur efficace de celui où le pic est maximal. Sous J avec la charge vers le cœur, le tronçon entre couches internes à X 115,15 et Y 80,90 mm porte 431,55 mA efficaces et 495,44 mA au maximum. Sa perte est de 0,554 mW sur cette fenêtre. Le tronçon critique de masse à X 112,25 et Y 68,45 mm porte 364,96 mA efficaces et 456,86 mA au maximum. Les indices correspondent à l’ordre de l’extraction. Comparer les coordonnées en cas de changement de maillage.

## Reproduction et contrôles

Le [lecteur](trace.py) utilise les méthodes de H279 pour isoler les fenêtres closes de RetourH227. Le [fichier de contrôle](Trace.csv) identifie le circuit et la trace CSV conservée sous `~/.cache/cyclope-validation/H281`. Le [calcul](cuivre.py) reconstitue les courants de chaque étage des 28 trous V33 et 84 trous GND à partir des matrices H232. Il intègre les produits d’interpolants linéaires sur les pas irréguliers. Il recherche les pics sur les sommets de l’enveloppe convexe des courants simultanés et les vérifie par parcours de toutes les dates sur le tronçon retenu. Les courants efficaces radio recoupent ceux de H279 à moins de 1 nA numérique. Le modèle ramène les condensateurs radio au WROOM et ceux du convertisseur à U3.

Sous environnement jetable à basse priorité, utiliser `python3 cpu.py trace python3 trace.py CHEMIN/RetourH227.raw` ou fournir le fichier d’index de l’archive complète. Lancer ensuite `python3 cpu.py trajets python3 cuivre.py`. Un rejeu plus avancé ajoute les fenêtres disponibles. [Journal CPU](ChargeCPU.csv) et [AMDEC](AMDEC.csv).
