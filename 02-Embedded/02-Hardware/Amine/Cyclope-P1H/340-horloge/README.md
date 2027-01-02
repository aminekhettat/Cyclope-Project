# H340 · Couplage entre U161 et l’alimentation caméra

La méthode de [H249](../249-couplage-camera/README.md) est appliquée à H333. Les [retours](../335-boucles/README.md) et les [résistances](../334-cuivre/README.md) proviennent du même cuivre. Six ports, sept condensateurs et cinq liaisons sont couplés par une matrice d’inductances mutuelles. Le courant de référence du tampon d’horloge est périodique à 24 MHz. Le calcul jusqu’à la douzième harmonique ignore le continu et la dynamique de la source. Une excursion alternative crête à crête ne se soustrait pas directement de la marge continue. Le banc teste la sensibilité à la durée du front, à la capacité effective, à l’ESR et à l’ESL. Rejouer avec `bash recalcul.sh` après H334 et H335 sous garde CPU.

## Résultat

**L’excursion calculée à J2 augmente nettement.** À 50 % de capacité, ESR 20 mΩ, ESL 0,5 nH et cuivre J à 70 °C, la [réponse à 24 MHz](Couplage.csv) compare la même impulsion périodique avec [H227](../249-couplage-camera/Couplage.csv).

| Front de courant de U161 | U161 sur H227 | U161 sur H333 | J2 sur H227 | J2 sur H333 |
|---|---:|---:|---:|---:|
| 0,5 ns | 189,75 mV | 182,78 mV | 25,68 mV | 48,99 mV |
| 3 ns | 115,66 mV | 111,43 mV | 15,58 mV | 29,79 mV |

Le calcul regroupe [720 réponses](Couplage.csv). Sur les [30 sensibilités](Plage.csv) du front à 0,5 ns, la plage à J2 est de 44,11 à 57,63 mV crête à crête. Les deux cartes ont des chemins et des couplages différents. La réduction de l’inductance de liaison propre de 14,05 à 10,96 nH ne suffit pas à réduire la tension induite à J2. À 240 MHz, le [module du transfert](Harmoniques.csv) vers J2 atteint 1,289 Ω contre 0,678 Ω sur H227.

Le [test de bande](Bande.csv) donne 17,64 mV jusqu’à 120 MHz et 48,99 mV jusqu’à 288 MHz pour le cas central à front rapide. Ignorer les mutuelles porterait le second résultat à 57,27 mV. La projection des retours sur le plus court chemin et la coupure du spectre interdisent une conclusion absolue sur le bruit. Mesurer simultanément U161 et J2, contrôler le front et la capacité effective de C161 avant de décider d’un changement. Le front de 3 ns est une sensibilité du courant imposé. R32 ne fixe pas à elle seule ce front.

[Matrice d’inductance](LH333.csv) · [Journal CPU](ChargeCPU.csv) · [AMDEC](AMDEC.csv).
