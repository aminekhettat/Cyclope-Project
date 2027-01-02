# H283 · Courant du via commun à la radio et à la caméra

**Conserver H227 comme témoin.** La pointe dépend de la recharge de C10 et C11. Dans le scénario J fin avec 120 mA reportés vers le cœur caméra, le tronçon entre couches internes à (115,15 / 80,90) mm voit 758 mA en crête contre 397 mA pour la liaison radio seule. Une coupure de la mesure de tension reste critique même avec un échauffement moyen faible.

## Calcul sur cuivre rempli

Les [384 résultats](modele.py) combinent les matrices de résistance V33 et GND à 70 °C de [H282](../282-partage/README.md) et les inductances mutuelles de H270. H281 concentrait le découplage à la source. H282 redistribuait les courants de condensateurs imposés et donnait 848 mA à 25 ns. Ici huit condensateurs se partagent la charge selon leur impédance, avec 50 % de capacité, ESR 20 mΩ et ESL 0,5 nH chacun. Le solveur propage par exponentielle matricielle les courants imposés interpolés entre moyennes de charge de 550 à 610 µs. Les deux lois de nœud et le bilan du via sont vérifiés à 0,1 µA. Les témoins historique et sansL isolent les effets résistifs et inductifs.

[Résultats complets](Synthese.csv) de 600 à 610 µs. Extrait à 2 ns, maillage fin. Le scénario cœur affecte toute la charge auxiliaire au chemin de D481 pour tester la sensibilité. Cette affectation ne qualifie pas D481 à 120 mA.

| Cuivre | Auxiliaires | Pic via mA | Efficace mA | Pertes tronçon mW | Pic liaison mA | Minimum U4 V |
|---|---|---:|---:|---:|---:|---:|
| J | cœur | 757,59 | 504,79 | 0,758 | 396,96 | 3,226 |
| J | local | 637,59 | 392,06 | 0,457 | 397,01 | 3,233 |
| P | cœur | 755,02 | 508,66 | 0,769 | 421,61 | 3,236 |
| P | local | 635,01 | 395,89 | 0,466 | 421,22 | 3,239 |

Pour J cœur, la hausse adiabatique sur 10 µs vaut 0,478 mK avec 15 µm sur 60 % du périmètre. La répétition, le courant continu, la métallisation garantie et la tenue mécanique restent à vérifier. Les deux profils utilisent la même excitation H271. Sous J cœur, de 25 à 2 ns, la pointe du via passe de 746 à 758 mA mais celle de U3 de 3,435 à 5,136 V. Cette dernière dépend de la reconstruction des fronts sans rétroaction du convertisseur. Aucune conclusion de surtension réelle ou de stabilité ne découle de cet extrême.

## Recoupement LTspice

Sur 1,5 µs à partir de 607,505 µs, J fin cœur à 10 ns, comparer le via, la liaison, C10 et C11 à neuf instants. Les [deux premiers rejeux](Accord.csv) échouent. Avec conditions initiales explicites, écart maximal 95,93 mA de cause non isolée. Avec translation simple, 181,26 mA car la dérive due au courant initial du condensateur manque. Dans [Variation](variation.py), on intègre le courant initial en ajoutant le terme t I₀/C à la source série selon son orientation. Les [36 écarts](Variation.csv) restent sous 5,51 µA pour un critère de 1 mA. Ce test contrôle les équations sur un extrait, sans valider les valeurs parasites physiques.

Depuis ce dossier, utiliser les données archivées H282 et lancer sous surveillance CPU le calcul puis la vérification des trois journaux signés par empreinte de leur fichier de simulation.

```bash
python3 cpu.py redistribution python3 modele.py J-fin J-large P-fin P-large
python3 cpu.py controle python3 verifier.py
```

## Sûreté

Les [coupures simulées](../282-partage/Coupures.csv) distinguent deux cas. Au via commun, 38 contacts dont U4 et R9 sont isolés de la source. Au via de R9 seul, le WROOM reste raccordé. Avec R10 intact, FB peut tomber à zéro et la sortie monter. La protection de [TI, TPS63802, pages 6 et 12](https://www.ti.com/lit/ds/symlink/tps63802.pdf) intervient entre 5,5 et 5,9 V en montée. Le [WROOM, page 27](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) admet 3,6 V au maximum. Il manque donc au moins 1,9 V de protection dans le second cas. Vérifier une prise directe sur la sortie et traiter séparément R9 ouvert. [AMDEC](AMDEC.csv).
