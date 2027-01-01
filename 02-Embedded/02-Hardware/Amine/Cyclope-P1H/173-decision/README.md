# Cyclope Gen3 · Décision H173 sur la distribution et le séquencement

**Conserver [H164 Renfort](../164-diodes/Renfort/Cyclope.kicad_pro) comme base électrique d’étude. Suspendre le gel du schéma caméra.** Le diagnostic aval nécessite une décision d’architecture. La validation produit reste bloquée.

## La radio explique-t-elle les défauts de tension caméra ?

Dans le [modèle continu H164](../164-diodes/Domaine.csv), passer le WROOM de 355 à 95 mA représente un décalage de l’émission hors de l’acquisition. Aucune hypothèse de débit BLE ou de durée d’émission. Le [calcul](bilan.py) associe les 108 paires strictement identiques hors radio, puis les compare à 40 et 80 mΩ de boucle de nappe avant correction thermique. Chaque ligne comprend trois tensions à vide, deux résistances de cellule, trois charges auxiliaires et deux conditions USB. Ce décompte ne donne pas une probabilité de réussite.

| Profil et boucle | Conforme avec et sans émission | Conforme seulement sans émission | Seulement en émission | Échec dans les deux cas |
|---|---:|---:|---:|---:|
| Fiche, 40 mΩ | 20 | 2 | 0 | 14 |
| Fiche, 80 mΩ | 20 | 2 | 0 | 14 |
| Capture, 40 mΩ | 10 | 0 | 0 | 26 |
| Capture, 80 mΩ | 0 | 0 | 0 | 36 |
| Pointe, 40 mΩ | 0 | 0 | 0 | 36 |
| Pointe, 80 mΩ | 0 | 0 | 0 | 36 |

Les [deux cas récupérés](Paires.csv) sont les mêmes aux deux résistances de nappe. Ils concernent la cellule de 140 mΩ à 3,32 V sans câble et les charges auxiliaires de 6 ou 10 mA. SYS gagne environ 145 mV. Pour le profil Capture, les dix paires acceptées à 40 mΩ ont toutes une charge auxiliaire de 6 mA. **Décaler la radio ne récupère aucun cas Capture en échec.** L’[effet de la section et de la résistance AL1](../164-diodes/Leviers.csv) et la charge des traducteurs sont à vérifier en premier. Les [résultats par source](Radio.csv) supposent 500 mA disponibles dans les cas USB et ne démontrent pas le droit de les prélever.

## Quelle variante conserver ?

| Élément | Décision et preuve |
|---|---|
| Cuivre | [H167](../167-bilan/README.md) fournit la [comparaison des 27 trajets](../167-bilan/Comparaison.csv), le [criblage thermique](../167-bilan/Thermique.csv) et les [vias](../167-bilan/Vias.csv). H164 supprime un via USB_DP, de 319 à 318 au total, gain de 0,31 %. GND reste à 68 et V33 à 28. |
| Implantation | 166 positions, quatre couches, épaisseur de 1 mm, WROOM-1-N16R8 et AXP2101 conservés. [H165](../165-adc/README.md) est une proposition de quatre changements de valeur pour les ADC amont. [H170](../170-lx/README.md) est une copie séparée, avec une baisse de 0,39 mW sur LX pendant le plateau Capture TX. Aucun cumul implicite des variantes. |
| KiCad | Relecture des rapports H164, H165 et H170. Aucun écart ERC, de connexion ou de parité. Zéro sur les quatre profils expérimentaux dont 0,11 avec retrait 0,30 mm. Les 106 écarts de référence subsistent contre 108 sur H155. [Procédés à confirmer](../156-distribution/Procede.md). |
| Risques | Le [registre consolidé](Registre.csv) ajoute 17 observations aux 124 de H167. Les 141 constats historiques incluent des essais et variantes abandonnées. Plusieurs peuvent décrire un même risque. Aucune clôture sur simulation seule. |

## Décisions et essais requis par ordre de priorité

1. **Observation aval.** Les deux ponts amont ne voient pas un interrupteur ouvert. L’option à instruire après arbitrage est un superviseur surveillant les trois rails indépendamment des délais logiciels, avec inhibition et mémorisation du défaut. Comparer à un multiplexeur et au banc externe. Un superviseur sur PCB ne couvre pas à lui seul la résistance ni la rupture de la nappe. Sur la base existante, tester au module avant chaque commande et pendant la vidéo. Ne pas utiliser les appuis de [H168](../168-rearmement/README.md) comme preuve de tension. [H169](../169-armement/README.md) montre les pertes entre lectures.
2. **Arrêt.** Le délai de 2 ms est insuffisant dans deux voies du [banc H171](../171-decharge/README.md). [H172](../172-repos/README.md) teste une confirmation de repos à trois voies. Obtenir les contraintes d’arrêt du module, ses capacités et ses courants, notamment en perte simultanée de ESP_EN. Mesurer les retours hors alimentation et les fronts de RESETB, PWDN et XCLK.
3. **Sécurité d’alimentation.** Confirmer le profil usine AXP2101 et le pack, les limites avant firmware et la décharge des sources. Qualifier la charge seule, la reprise, le bouton bloqué, le retrait USB, les transitoires, l’ESD et le courant selon la source. Conserver les réserves du [bilan H156](../156-distribution/Synthese.md) et de [H166](../166-retour-adc/README.md).
4. **Produit.** La [masse haute H164](../164-diodes/Masse.csv) dépasse de 5,56 g le plafond de 50 g. Les températures peau et cellule en charge et en acquisition, l’antenne et les accès mécaniques restent à confirmer. Aucune dérogation, fabrication, mise sous tension ou publication.

## Reproduction

Depuis ce dossier, sous jetable.py à priorité basse, exécuter `python3 cpu.py registre python3 registre.py` puis `python3 cpu.py bilan python3 bilan.py`. Le premier vérifie les admissions et reprises enregistrées de H157 à H172. Le second contrôle les paires, les totaux de vias et les rapports KiCad archivés. Les [admissions H173](ChargeCPU.csv) sont séparées. Voir chaque étude pour les calculs originaux.
