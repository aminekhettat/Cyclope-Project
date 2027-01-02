# H335 · Boucles d’alimentation et retours de H333

Comparer les [boucles de H227](../233-boucles/README.md) et la [géométrie de H333](../333-angle/Correction/Cyclope.kicad_pcb) à excitation identique. Les 19 chemins comprennent les deux côtés du convertisseur et la bobine, les alimentations de la caméra, le tampon XCLK et la radio. L’inductance dépend de la distribution réelle du courant dans la masse. Le plus court chemin sur le cuivre et un rayon de filament imposé donnent une estimation. Le modèle ne remplace ni un solveur de champ ni les mesures sur prototype. Les résultats des 56 cas de partage intègrent les mêmes hypothèses de front que H233.

## Excursions sur fronts imposés

À 50 % de capacité effective avec les mutuelles, 0,5 nH d’ESL et 20 mΩ d’ESR par condensateur, la [comparaison](ComparaisonBanques.csv) donne les résultats suivants. Les fronts sont les sollicitations de H233. La contribution de la source amont pendant la rampe est négligée.

| Boucle | Front | L équivalente H333 | Pic H227 | Pic H333 | Pic H333 sur front dix fois plus long |
|---|---:|---:|---:|---:|---:|
| Entrée U3 | 5 ns | 5,325 nH | 717,81 mV | 717,68 mV | 133,86 mV |
| Sortie U3 | 5 ns | 3,586 nH | 310,69 mV | 299,31 mV | 45,75 mV |
| Radio | 100 ns | 8,433 nH | 55,53 mV | 53,18 mV | 33,64 mV |
| DOVDD | 10 ns | 20,100 nH | 122,22 mV | 122,39 mV | 21,34 mV |
| AVDD | 10 ns | 4,991 nH | 22,35 mV | 22,32 mV | 8,83 mV |
| DVDD | 10 ns | 12,952 nH | 133,43 mV | 134,64 mV | 42,22 mV |
| U161 | 0,5 ns | 4,169 nH | 352,39 mV | 359,04 mV | 38,80 mV |

Le gain de 11,38 mV en sortie de U3 coexiste avec une dégradation de 6,64 mV sur U161. L’entrée U3 reste le premier point à sonder. Le passage à 50 ns laisse encore une excursion supérieure au budget de tri de 50 mV à l’entrée. Pour la [boucle de L1](Bobine.csv), 2,938 nH parasites donnent 20,6 à 34,4 mV selon la pente déduite de la tension et de l’inductance de puissance. Les essais à fronts imposés sont des sensibilités distinctes. Ne pas additionner leurs maxima ni les reporter sur les minima continus.

Comparer sur le même exemplaire VIN–PGND, VOUT–PGND, LX1–LX2, U4, J2 et U161, en mesurant aussi la pente du courant. Documenter la bande de mesure et la boucle de la sonde. Une variation de capacité demande un nouveau contrôle de stabilité du convertisseur.

[19 chemins](ComparaisonBoucles.csv) · [76 fronts](Fronts.csv) · [Mutuelles](Mutuelles.csv) · [AMDEC](AMDEC.csv) · [Trace CPU](ChargeCPU.csv). Relancer `bash recalcul.sh` en environnement jetable à basse priorité.
