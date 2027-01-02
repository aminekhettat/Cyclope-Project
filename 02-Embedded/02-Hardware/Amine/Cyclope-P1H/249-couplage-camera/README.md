# H249 · Couplage d’alimentation entre l’horloge et la caméra

**Conserver C19 et C161 à 100 nF.** Augmenter l’un ou l’autre ne réduit pas le bruit transmis à J2 dans ce réseau. Le front de courant de U161 et le trajet de retour vers la caméra méritent une mesure simultanée. Le modèle ne permet pas de déduire une tension minimale absolue de la caméra.

## Résultat pour la composante périodique

[Étude des six ports](Couplage.csv). Courant IaU161 du [banc H236](../236-marge-io/CaptureJ.cir), 24 MHz, hypothèse de cuivre J à 70 °C, capacité effective de 50 %, ESR de 20 mΩ, ESL de 0,5 nH. Les valeurs sont des excursions crête à crête calculées en mV pour les douze premières harmoniques. La composante continue est exclue.

| Carte ou essai de valeur | U161, front 0,5 ns | J2, front 0,5 ns | J2, front 3 ns |
|---|---:|---:|---:|
| H227 | 189,75 | 25,68 | 15,58 |
| V1 | 189,75 | 25,68 | 15,58 |
| V2, C19 à 1 µF | 189,75 | 25,68 | 15,58 |
| V1 avec C161 seul à 1 µF | 190,78 | 26,00 | 15,87 |

Pour le front initial de H227, les ports U95, U96, U97 et U109 donnent respectivement 4,85, 25,53, 11,84 et 0,23 mV crête à crête. L’énergie dissipée par unité de temps dans le réseau passif vaut 1,57 µW pour cette seule excitation. Elle est répétée dans le fichier sur les six lignes de port. Ne pas additionner ces six valeurs.

Les [30 scénarios par configuration et front](Plage.csv) font varier le cuivre J ou P, la fraction effective de 25 à 100 % et, un paramètre à la fois, ESR de 5 à 50 mΩ ou ESL de 0,25 à 1 nH. Sur H227 le résultat à J2 s’étend de 22,14 à 32,11 mV pour le front initial. L’élargissement du courant à charge constante ramène la plage à 13,30–19,57 mV pour 3 ns.

## Limites de l’estimation

La [sensibilité à la bande](Bande.csv) change le résultat. Sur H227 J au point central et à 0,5 ns, la fondamentale seule donne 0,49 mV crête à crête à J2. Les cinq premières harmoniques donnent 9,16 mV et les douze premières 25,68 mV. Retirer artificiellement les mutuelles en conservant les résistances partagées donne 48,66 mV dans ce dernier cas. Le choix du chemin de retour et les hypothèses inductives sont déterminants.

Le modèle s’arrête aux pads J2.14 et J2.10. La réponse de U151, le courant via R95, les autres commutations, le câble, les capacités du module, les pertes distribuées, le rayonnement et les boîtiers ne sont pas représentés. L’impédance amont est supposée élevée en alternatif. Les termes inductifs de H233 sont géométriques. Aux fréquences hautes, les longueurs de piste et les plans rendent le modèle localisé incertain. Ne pas superposer ces pics au minimum temporel H236. Le paramètre de front représente le courant consommé par le buffer. Il ne prescrit aucune modification de la résistance de série de la ligne XCLK.

Après autorisation, relever simultanément DOVDD aux bornes de C161, J2.14 par rapport à J2.10 et la tension au capteur, avec et sans horloge. Comparer les mêmes limites de bande en post-traitement. Mesurer aussi le niveau et le temps de transition XCLK au bout de la nappe. Vérifier la marge de timing et la disponibilité du signal avant de retenir un changement du buffer.

## Reproduction et contrôles

1. Rejouer liaisons.py puis matrices.py sous jetable.py à priorité basse, chacun avec python3 cpu.py et un libellé propre. Les chemins DOVDD et GND sont extraits séparément des cartes remplies H227 et V1. La géométrie V2 du [contrôle H245](../245-cem/Audit.csv) est celle de V1.
2. Les sept boucles capacitives rejoignent leurs ports respectifs. C19 et C152 sont ramenés à J2 comme dans H233. C91, C93, C95, C109 et C161 alimentent respectivement U95, U96, U97, U109 et U161. Les cinq autres boucles relient J2 aux ports logiques avec retours distincts. Les deux matrices inductives sont identiques, définies positives, et les sous-matrices IO et XCLK recoupent H233. Les matrices résistives H232 et H245 sont ramenées aux différences entre les ports logiques et J2, avec le facteur à chaud de 1,1965.
3. Rejouer spectre.py puis limites.py sous le même contrôle. Le courant de 42,93 mA est obtenu par convolution d’un rectangle de 3 ns avec une fenêtre de moyenne de 0,5 ns. Les sensibilités de 1, 2 et 3 ns gardent la charge à 128,8 pC par période. Chaque [harmonique](Harmoniques.csv) résout le système à douze branches couplées. Le calcul vérifie la réciprocité, la conservation du courant, le bilan de puissance et l’égalité des énergies temporelle et spectrale. Passer de 4 096 à 8 192 points par période change les amplitudes crête à crête de moins de 0,0027 mV. Cela vérifie l’échantillonnage des douze harmoniques retenues. La convergence en bande demeure ouverte.
