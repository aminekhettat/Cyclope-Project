# H265 · Ondulation entre J2 et le module caméra

**Conserver C19 et les protections de H227.** La copie V2 n’apporte aucun gain démontré sur le bruit transmis par l’horloge. Une mesure aux seules bornes de J2 ne permet pas de déduire le bruit au capteur. Le niveau du parasite qui atteint J2 depuis le convertisseur reste inconnu.

## Résultat à bande identique

Le [calcul de bande](Bande.csv) reprend le courant impulsionnel de U161 à 30 pF de charge, front de 0,5 ns. Le point comparé utilise le cuivre J, 50 % de capacité effective sur le PCB et une nappe à 20 mΩ et 5 nH par conducteur. Le module hypothétique porte 100 nF avec 20 mΩ et 0,5 nH. Valeurs crête à crête calculées en mV pour cette seule excitation.

| XCLK | Bande haute | J2 sans nappe | J2 avec nappe | Module | U161 |
|---|---:|---:|---:|---:|---:|
| 20 MHz | 240 MHz | 22,854 | 12,537 | 0,577 | 168,63 |
| 24 MHz | 240 MHz | 23,032 | 12,635 | 0,581 | 169,90 |
| 24 MHz | 288 MHz | 25,682 | 14,090 | 0,651 | 189,15 |

La comparaison à 240 MHz utilise douze harmoniques à 20 MHz et dix à 24 MHz. Le modèle donne moins de 5 µV de différence au module pour ce cas. L’écart calculé entre les deux bandes à 24 MHz est beaucoup plus grand. Mesurer les deux horloges avec les mêmes sondes et la même bande. Ne pas additionner ces résultats au bruit RC de [H264](../264-cadence/README.md), qui contient déjà le courant de U161.

Les [1 152 scénarios](Spectre.csv) croisent H227, V1 et V2, les deux cuivres, la fraction de capacité carte de 50 ou 100 %, la résistance de chaque conducteur de 10 ou 20 mΩ à 25 °C, son inductance de 5 ou 25 nH, un découplage de module de 100 nF ou 1 µF, une ESL de module de 0,25 à 1 nH, deux horloges et deux fronts. Les [384 comparaisons par copie](Paires.csv) indiquent un écart inférieur à 0,08 µV sur le module pour V2. Une différence aussi faible ne justifie aucun changement. Les [extrêmes](Bilan.csv) à douze harmoniques restent sensibles à la bande. La forte excursion estimée sur U161 demande une vérification à ses propres bornes.

## Risque en dessous de la fréquence d’horloge

Dans le [témoin Direct](../254-bobine/Trace-650-700.csv), la [composante principale](Raies.csv) de 0,5 à 6 MHz est à **1,46 MHz** sur L1, le courant source, VIN, V33 près de U3 et le port WROOM. Le spectre utilise 50 µs à 475 mA, une fenêtre de Hann, des pas interpolés de 1 et 0,5 ns et une résolution de 20 kHz. Les amplitudes sont indicatives. La simulation Direct omet les inductances locales des banques. Sa fréquence ne préjuge pas de tous les modes du TPS63802.

Le [gain entre J2 et le module](Resonance.csv) suppose la tension différentielle de J2 imposée. Avec les 24 combinaisons passives, les pics se situent de 0,689 à 4,947 MHz, avec des gains de 1,56 à 16,22. À 1,46 MHz, les [gains](Transfert.csv) se situent entre 0,279 et 2,358. Le cas le plus amplificateur à cette fréquence utilise 10 mΩ et 5 nH par conducteur et 1 µF avec 0,25 nH. Le calcul suppose deux inductances de conducteur indépendantes et aucune charge dynamique du capteur.

**Critère de mesure conditionnel.** En J avec 31 mΩ pour U151 et 10 mΩ par branche, la garde restante de H264 à 20/10 MHz et acquittement établi est de 0,758 mV. Un parasite supplémentaire à 1,46 MHz de seulement 0,321 mV crête à J2 pourrait l’épuiser dans le cas le plus amplificateur. Ce [budget](Budget.csv) suppose le cumul défavorable et une seule composante supplémentaire. Une valeur nulle signale une garde déjà épuisée. Le contrôle exige de caractériser le bruit propre de la chaîne de mesure sous ce niveau. L’amplitude VIN ne donne pas celle de J2. Il manque le transfert via SYS, ALDO, U151, les masses et les chemins de couplage.

## Modèles et contrôles

- Le [réseau](reseau.py) reprend les douze branches couplées de [H249](../249-couplage-camera/README.md), les résistances partagées, les ESR de 20 mΩ et les ESL de 0,5 nH sur carte. Il ajoute le retour de la nappe et la charge capacitive différentielle du module. Les hypothèses de nappe prolongent [H64](../64-masses-nappe/README.md). Elles exigent confirmation du module, de ses capacités et des inductances de boucle.
- Le [banc LTspice](Module.cir) vérifie les impédances complexes à J2, au module et à U161 pour douze fréquences entre 20 et 240 MHz. Le [pilote](pilote/Module.txt) signalait un nœud flottant en continu dans ce modèle purement alternatif. Une référence de 1 GΩ sur J2 donne un [journal sans avertissement](Module.txt). Les [deux séries de 36 contrôles](Verification.csv) restent sous 0,00003 ppm et 0,000001 degré d’écart numérique avec le calcul matriciel. La première lecture de H249 a échoué sur la notation décimale de la fraction unitaire. Le contrôle corrigé recoupe tous les cas à vide à 24 MHz.
- Le [second banc](Nappe.cir) impose 1 V AC à J2 à 1,46 MHz. Le [journal](Nappe.txt) confirme les [24 transferts](Controle.csv). Les chiffres de concordance vérifient les équations. Les tolérances physiques sont bien supérieures.
- La carte réelle reste à vérifier avec le module final, son courant vidéo, la géométrie des masses et le couplage des conducteurs. Relever simultanément U161, J2.14 par rapport à J2.10 et les bornes du condensateur du capteur, à cadence stable puis pendant les transitions radio. Documenter les spectres avec XCLK actif puis inactif et plusieurs niveaux de batterie. [AMDEC](AMDEC.csv).

## Reproduction

Sous environnement jetable à priorité basse, sans Blender. Conserver les [admissions CPU](ChargeCPU.csv) et le [suivi des calculs](ChargeCalcul.csv).

```bash
python3 cpu.py reseau python3 reseau.py
python3 lancer.py
python3 calcul.py ac python3 spectre.py
python3 calcul.py resonance python3 resonance.py
python3 cpu.py raies python3 raies.py
python3 nappe.py
python3 cpu.py confrontation python3 verifier.py
```
