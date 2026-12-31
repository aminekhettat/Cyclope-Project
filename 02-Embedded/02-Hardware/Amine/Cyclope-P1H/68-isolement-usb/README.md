# H68 · Peut-on garder 12 µF derrière la protection USB ?

**Oui dans le modèle si U2 isole assez vite la prise. La mesure sur prototype reste décisive.** La variante H68 réduit le courant du pont de 996 à 100 µA environ à 5,5 V. Elle économise une résistance par rapport à [H67](../67-usb-esp/README.md). Sa dépendance au blocage inverse empêche de la retenir sur le produit à ce stade.

[Exigences](exigences.md) · [Schéma du détecteur](Presence.pdf) · [Résultats LTspice](iso.csv) · [Limites calculées](limites.csv) · [AMDEC](AMDEC.csv)

## 1. Quel phénomène faut-il mesurer ?

À la déconnexion, la capacité en aval de U2 peut maintenir TP10 à travers le canal conducteur. Le [TPS259474L, §7.3.7 et tables 6.5 et 6.6](https://www.ti.com/lit/ds/symlink/tps25947.pdf) ajuste la conduction en continu et dispose aussi d’un comparateur rapide. Le seuil rapide correspond à une différence de 22,3 à 36,45 mV en sens inverse. Dans le modèle résistif, même 0,4 mA traversant 45 mΩ ne produisent que 18 µV. Appliquer le temps rapide de 1 µs à cette décharge lente donnerait une confiance injustifiée. Le fonctionnement de la boucle analogique est déterminant.

L’[archive TI SLVMDJ6A](https://www.ti.com/lit/zip/slvmdj6) consultée porte l’empreinte SHA-256 9bfd3f61435af48179c56bf8c4d9911471154511db272241a9b4c2a9c9c28a2b. La bibliothèque TPS25947x_TRANS.lib est chiffrée pour PSpice. Le [banc LTspice 26.2.1](isoH68.cir) impose donc un délai et un courant de retour, sans prédire les performances de U2.

## 2. Conditions et résultats

Les [16 cas statiques H67 avec rh = 49900](../67-usb-esp/ajuste.csv) couvrent le pont 49,9 kΩ + 330 Ω sur 4,99 kΩ. Extrêmes de 4,3646 à 4,7382 V. Les deux ponts UV et OV restent indépendants. À 5,5 V, les trois branches résistives du banc tirent ensemble 379 µA environ. Ajouter la consommation des circuits actifs et qualifier la suspension au port.

Départ à 5,5 V sans charge aval, 2, 12 ou 47 µF derrière U2 et 264 ou 470 nF sur la prise. Les 470 nF représentent une sensibilité à de la capacité additionnelle. Fuites imposées de 0, 10, 50 ou 100 µA vers la prise. Les valeurs publiées par TI à d’autres tensions ne bornent pas ces fuites à 5 V. Seuil SENSE bas, pont défavorable et fuite de −25 nA. Même critère intermédiaire que H67, SENSE inférieur à 95 % du seuil à 2,98 ms. Les [20 µs du TPS3808, §6.6](https://www.ti.com/lit/ds/symlink/tps3808.pdf) concernent des conditions d’essai spécifiques. Il faut relever la sortie réelle.

| Délai imposé | Cas satisfaisant le critère sur 24 |
|---|---:|
| Immédiat | 24 |
| 0,5 ms | 21 |
| 1 ms | 18 |
| 1,5 ms | 10 |
| 2 ms | 2 |
| 20 ms, équivalent à une absence de séparation durant la mesure | 0 |

Les 75 succès sur 144 décrivent la grille testée. Aucune probabilité de défaillance n’en découle. Le [calcul de contrôle](controle.py) applique une première décharge avec les capacités réunies puis une deuxième avec la seule capacité d’entrée et le courant de retour. Écart maximal de 0,150 mV avec LTspice sur TP10. Les deux calculs partagent les mêmes hypothèses physiques.

Pour borner le délai, supposer TP10 maintenu à 5,5 V jusqu’à l’isolement. Après séparation, le temps requis est R × C × ln((5,5 − V∞)/(Vlim − V∞)), avec R la résistance équivalente des trois ponts, V∞ la tension entretenue par les fuites et Vlim la tension de prise au critère SENSE. Le retrancher de 2,98 ms. À 264 nF et 10 µA, il reste 1,8645 ms. À 470 nF et 100 µA il reste seulement 207,5 µs. Ces limites supposent les ponts intacts. Requalifier après toute évolution de U2, des résistances ou des condensateurs.

## 3. Essai de réception V1, V7, V9 et V18

Instrumenter TP10 côté prise, TP11 côté AXP, TP31 côté entrée logique et V33. Enregistrer un témoin indépendant du contact VBUS, synchronisé avec les tensions. Mesurer aussi le courant inverse et son signe. Étalonner le décalage des voies. Déclencher sur l’ouverture physique, car utiliser la chute de TP10 masquerait une partie du retard.

Exporter un CSV séparé par des points-virgules avec en-tête `t_s;contact;TP10;TP11;TP31;V33`. Temps en secondes, tensions en volts, contact fermé à 1 puis ouvert à 0. Capturer au moins 100 µs avant et 5 ms après, avec pas maximal de 5 µs. Exemple pour 10 mV et 1 µs d’incertitude par mesure, à adapter aux instruments.

~~~sh
python3 traces.py capture.csv 0.010 0.000001
~~~

Le [lecteur](traces.py) vérifie que TP31 commence haut et reste bas avant 3 ms jusqu’à la fin des échantillons, avec marge sur tension et temps. Critères logiques de 0,75 et 0,25 × V33. TP11 reste diagnostique. Le test suppose V33 alimenté et une seule ouverture. Les douze tests synthétiques du lecteur ne remplacent aucune capture. Vérifier séparément les impulsions entre échantillons, les retours rapides du câble, V33 coupé, les températures extrêmes, la veille, le mode ROM et le courant autorisé selon [H66](../66-autorisation-usb/interface.md). Aucune autorisation de charge ne peut être tirée de TP31 seul.

## 4. Impact monocarte

| Périmètre provisoire | Poses codées | Codes distincts |
|---|---:|---:|
| H60 deux fronts | 114 | 48 |
| H60 avec détecteur H67 | 121 | 51 |
| H60 avec détecteur H68 | 120 | 50 |

Les deux variantes sont alternatives. Elles ne couvrent pas les ajouts éventuels de H66. [Six poses proposées](nomenclature.csv) de 0,6121 à 1,0663 USD indicatifs hors assemblage. [Catalogue](catalogue.csv) issu du relevé H67. Deux nouveaux codes, C25104 et C852823. [Liste projetée](reperes.csv) de 120 composants, deux options et 31 points de test. Seuls les [sept repères du bloc](serigraphie.csv) ont été contrôlés sur cette projection KiCad, sans noms de signaux.

ERC propre, 21 broches contrôlées. Projection temporaire quatre couches, 42 × 19 mm, passifs 0402. Parité et géométrie sans écart aux deux règles de 0,15 et 0,20 mm. Les [onze liaisons ouvertes](drc.rpt) expliquent le code DRC 5. La disponibilité d’espace sur la carte complète reste à prouver.

Pour reproduire, depuis ce répertoire dans l’arborescence du projet, relire le journal LTspice puis régénérer la variante avec KiCad 9 et pcbnew.

~~~sh
python3 -B controle.py
python3 -B variante.py
python3 -B schema.py
python3 -B placement.py
python3 -B essais.py
~~~
