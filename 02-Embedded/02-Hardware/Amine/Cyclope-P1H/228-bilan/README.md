# Cyclope Gen3 · H228 · Bilan de la distribution électrique

**Poursuivre sur [H227 Liaisons](../227-sda/Liaisons/Cyclope.kicad_pro), commit 34b15c6. Maintenir le blocage de fabrication et de mise sous tension.** H154, H155 et H156 Angle restent les témoins. Le fichier sérigraphié porte encore son identifiant historique. La variante est désignée par son dossier. Aucun transfert des propositions H165 ou des essais logiciels vers le schéma ou le firmware de référence.

## 1. Choix de la carte

| Critère | H155 | H227 | Preuve |
|---|---:|---:|---|
| J3.1 vers U1.33 à 20 °C | 66,872 mΩ | 62,277 mΩ | [27 trajets, courants et pertes](../223-led/Trajets.csv) |
| Avec retour de masse cuivre du pack | 79,160 mΩ | 74,565 mΩ | Somme des ports BAT et GND pack, composants et contacts exclus |
| AL1 vers U151 | 160,907 mΩ | 128,513 mΩ | Même maillage et charge |
| DOVDD vers J2 | 73,245 mΩ | 51,400 mΩ | Nappe exclue |
| Vias | 319 | 318 | [Par réseau](../187-bilan/Vias.csv), colonne H164 conservée. USB_DP passe de 3 à 2, gain total 0,313 %. GND 68 et V33 28 |
| DRC de référence | 108 | 96 | [29 largeurs, 45 isolements, 22 bords](../227-sda/reference.json) |
| DRC expérimental et profil 0,1016 mm | 0 et 12 | 0 et 0 | [Comparaison initiale](../156-distribution/Synthese.md) et [rejeu final](../227-sda/README.md) |
| ERC, connexions restantes, divergences | 0 | 0 | Quatre couches, 1 mm, 166 implantations |

Le calcul indépendant [par axes](../156-distribution/README.md) retrouve 71,902 mΩ pour les 73 mΩ estimés sur l’aller initial. La méthode surfacique évite de compter deux fois les intersections. Les [renforts USB](../164-diodes/README.md), les [neuf élargissements du voyant](../223-led/README.md) et la reprise SDA sont cumulés. Les copies [H225](../225-commandes/README.md) et [H226](../226-sda/README.md) dégradent des isolements. Le maintien des vias restants préserve les retours étudiés. Aucun minimum global démontré.

## 2. Effet des charges simultanées

À 70 °C cuivre, on impose 355 mA au WROOM, 100 mA sur la branche alimentant le cœur et 20 mA répartis également entre trois traducteurs. Cette combinaison de pointes est un essai statique. Elle ne sert ni de courant batterie ni de moyenne thermique. Sur le [plan V33](Simultane.csv), la chute vers U4 passe de 21,39 mV seul à 28,21 mV avec les deux autres branches. Les matrices H223 et H227 donnent le même résultat.

| Trajet | Aller V33 | Retour de masse | Total partiel |
|---|---:|---:|---:|
| WROOM | 28,21 mV | 5,33 mV | 33,54 mV |
| Branche cœur | 33,94 mV | 5,74 mV | 39,68 mV |
| U95 | 27,69 mV | 5,45 mV | 33,13 mV |
| U96 | 23,40 mV | 5,39 mV | 28,79 mV |
| U97 | 23,39 mV | 5,36 mV | 28,76 mV |

Le [calcul de superposition](audit.py) utilise V33 H227 et GND H164 inchangé. Le potentiel de retour des traducteurs est ramené de U1.41 à U3.8 en retranchant le port buck. La somme des puissances par trajet est contrôlée contre les deux matrices. Les [80 lignes](Boucles.csv) couvrent deux maillages, deux courants radio et quatre répartitions vidéo. Le WROOM passe de 33,39 à 33,54 mV en affinant les mailles et tombe à 14,94 mV à 95 mA sur le maillage fin.

Ces chutes sont incrémentales à source U3 idéale. Le courant d'entrée du convertisseur, les autres charges et le comportement dynamique sont exclus. Pour le cœur, le calcul associe le trajet jusqu’à D481.2 au retour depuis J2.10, avec courant de repos négligé. Il exclut D481, le régulateur, DVDD et la nappe. Ne pas déduire ces valeurs une seconde fois dans une simulation utilisant les matrices. Ne pas confondre les [858 mA agrégés](../156-distribution/Synthese.md), la crête d’inductance et le courant du pack.

## 3. Conditions de reprise par priorité

1. **Protection du cœur.** Sur [H194](../194-reservoir/README.md), 18 cas sur 54 dépassent 1,575 V avec charge nominale de 80 mA et départ à 1,50 V. Au seuil de 1,55 V sur C156, [H195](../195-delai/README.md) laisse seulement 42,74 ns dans le cas limite. Obtenir la tenue tension-durée du module et arbitrer la protection indépendante avant modification. Ne pas compter sur le logiciel pour limiter ce pic.
2. **Autorisation de la caméra.** Les [ADC amont](../165-adc/README.md) ne voient pas un interrupteur ouvert. Conserver les mesures amont et décider du contrôle aval avant de libérer le capteur. [H216](../216-bilan/README.md) couvre les dates de conversion, le défaut mémorisé et le redémarrage. Vérifier les trois rails indépendamment et l’absence de reprise spontanée après reset ou USB.
3. **Marge IO et pack.** Mesurer séparément contacts et retours de J2, confirmer la nappe et la résistance à chaud de U151. La [limite simulée](../221-commutation/README.md) descend à 83–84 mΩ si le retour vaut 30 mΩ. À 3,32 V à vide et 140 mΩ, [H206](../206-batterie/README.md) donne 0/72 cas conformes en émission et 30/72 sans émission. Le [rebond SYS](../208-rebond/README.md) ne doit pas réarmer la carte.
4. **Qualification.** Revoir [empilage et procédé](../156-distribution/Procede.md), [neuf perçages proches de la limite](../218-percages/README.md), stabilité du TPS63802, ESD, retour USB, antenne, échauffements en coque et autonomie. Le [cas haut](../223-led/README.md) reste à environ 55,56 g, soit 5,56 g au-dessus de la limite. Le [cuivre interne 35 µm](../222-bilan/README.md) aggrave la masse et certains défauts. Garder 18 µm au calcul.

## 4. Traçabilité

Le [registre](Registre.csv) consolide 214 observations ouvertes dont 116 en F3. Il conserve les répétitions historiques entre variantes. Les simulations sont conditionnelles, aucune mesure physique n’est revendiquée. Le journal [LTspice Masse H175](../175-nappe/README.md) reste incomplet malgré les traces sauvegardées. Attendre la fin du calcul ou une autorisation ciblée.

Rejouer sous jetable.py à priorité basse avec `python3 cpu.py audit python3 audit.py` puis `python3 cpu.py registre python3 registre.py`. [Journal CPU](ChargeCPU.csv). Le contrôle des liens H179 à H227 et les assertions numériques portent sur les fichiers archivés. Les calculs LTspice déjà documentés sur d’autres copies ne sont pas déclarés rejoués sur H227.
