# H196 · Vérification LTspice intermédiaire de H179

**Le minimum de la fenêtre longue est inférieur de 68 µV à la garde.** La fenêtre courte reste juste au-dessus. La simulation [Front179](../179-diagonale/Front179.cir) est encore en cours lors de ce contrôle. Elle doit aller à 35 µs. Aucune conclusion sur le plateau final ni sur la fin du calcul.

| Fenêtre | Points intérieurs | Date du minimum | LTspice | Intégration H184 | Différence |
|---|---:|---:|---:|---:|---:|
| 5 à 7 µs | 8 130 | 6,254 µs | 2,70505315 V | 2,70505226 V | +0,89 µV |
| 12 à 18 µs | 24 094 | 17,004 µs | 2,70493195 V | 2,70493121 V | +0,74 µV |

La tension est la différence entre les nœuds ji et ret au module. Le [lecteur](lecture.py) vérifie que le circuit correspond au fichier versionné, relit deux fois les mêmes 72 242 points et contrôle leur ordre et leur finitude. Les minima sont aussi comparés aux frontières interpolées. Les [extraits](Extraits.csv) conservent 17 points autour de chaque creux. Les [empreintes](Empreintes.csv) portent sur le circuit et les données numériques du préfixe, sans l’en-tête variable. Voir les [résultats](Minima.csv) et la [méthode indépendante H184](../184-fronts/README.md).

L’écart entre solveurs reste inférieur à 1 µV sur ces fenêtres. Le modèle physique est commun. Ni la marge de 53 µV ni le déficit de 68 µV ne sont des preuves de performance du capteur réel. L’objectif interne est 2,705 V. La limite projet de 2,70 V reste respectée sur ces deux fenêtres.

Rejouer depuis ce dossier sous jetable.py à priorité basse avec `python3 cpu.py prefixe python3 lecture.py /chemin/Front179.raw` sur les données du banc H179, avec le fichier cir homonyme adjacent. Le répertoire temporaire de simulation est destiné à être nettoyé après calcul. Les extraits seuls ne permettent pas de refaire la recherche exhaustive. [Journal CPU](ChargeCPU.csv) et [AMDEC](AMDEC.csv).
