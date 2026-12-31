# H57 · Arrêt de l’OV3660 sur perte de commande

**Décision de conception.** Écarter la commande simultanée directe et la temporisation RC seule comme protection contre une coupure. Conserver la séquence logicielle pour les arrêts prévisibles. Lors d’un défaut, il faut encore démontrer une alerte suffisamment anticipée, une mise en sécurité des signaux sans logiciel et le comportement des alimentations en perte brutale. La détection H56 seule ne garantit aucun délai de maintien. Aucun changement de carte.

## Protocole et résultats

Les [exigences](exigences.md) distinguent la sortie de plage de la décharge. À 12 ms les trois commandes descendent en 1 µs. Les temps des fichiers de délais sont exprimés en µs après cet instant. Pour D, A et I, mesurer au connecteur côté capteur après 80 mΩ respectivement DVDD à 1,425 V, AVDD à 2,6 V et DOVDD à 2,7 V (contrainte de la chaîne avec tampon). Ces seuils de travail donnent td, ta et ti. Les mesures zd, za et zi correspondent à 100 mV. La marge de séparation est le minimum de ta − zd et ti − za. La séparation complète est un objectif interne de robustesse. La [fiche OV3660, figure 2-6](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/res/OV3660_datasheet.pdf) impose aussi de traiter RESETB et MCLK avant la coupure du cœur. Ces signaux restent à vérifier.

| Essai | Deux ordres D puis A puis I respectés | Marge minimale | Pic vers la source I |
|---|---:|---:|---:|
| Commandes directes, sources maintenues | 0/4 | −487,125 µs | non mesuré |
| RC, sources maintenues | 4/4 | +2,401 µs | non mesuré |
| RC, chute immédiate | 0/4 | −328,013 µs | 14,02 mA |
| RC, maintien 100 µs | 0/4 | −227,796 µs | 15,52 mA |
| RC, maintien 1 ms | 4/4 | +2,401 µs | 14,02 mA |
| RC, maintien 4 ms | 4/4 | +2,401 µs | 0,56 mA |

[Calcul détaillé](bilan.csv) · [Sources maintenues](rails-delais.csv) · [Perte des sources](perte-delais.csv)

Les profils 0 à 3 représentent des charges résistives I/A/D en ohms de 220/80/18,75, 100k/100k/68k, 220/100k/68k et 100k/80/68k. Les deux sources 2,8 V et le 3,3 V chutent ensemble en 200 µs après le maintien. Les courants positifs mesurés dans les sources idéales incluent les effets capacitifs. À 1 ms, l’ordre est correct mais la branche I est encore alimentée au début de la chute. Vérifier la tension amont, la charge réinjectée et le courant admissible au vrai PMIC, y compris si une seule source s’effondre.

## Dimensionnement et limites

Deux [TPS22917](https://www.ti.com/lit/ds/symlink/tps22917.pdf) avec CT de 1 nF et décharge directe, un [TLV75515P](https://www.ti.com/lit/ds/symlink/tlv755p.pdf) avec diode amont modélisée, 1 µF effectif par sortie. Les trois rappels de 10 kΩ restent présents. Variante RC avec 1 kΩ série par commande et 10 nF, 220 nF, 1 µF vers la masse pour D, A, I. Cette variante ajouterait six poses aux 109 du chiffrage H56 avec SYS conservé. Aucune commande fournisseur. La source logique idéale de 20 Ω impose le niveau bas, hypothèse à réexaminer en haute impédance.

Pour un pilote de résistance totale Rs et un rappel Rp, le délai de franchissement vaut (Rs ∥ Rp) × C × ln[V33 × Rp / ((Rp + Rs) × Vseuil)]. Le [balayage](coins.csv) utilise V33 de 3,094 à 3,465 V, pilote de 10 à 70 Ω, résistances à 1 %, capacité effective de 60 à 110 %, seuil de 0,30 à 1 V pour D et de 0,35 à 1 V pour A et I. Sur 69 couples, 52 conservent l’ordre des commandes. Si la décharge de 1,3 µF passe par 240 Ω sur D et 300 Ω sur A, seuls deux couples assurent la séparation à 100 mV. Le plus rapide demande 2,2 et 15 µF et finit à 36,58 ms. Ces bornes de calcul restent à caractériser sur composants réels.

Avec 60 mA constants entre 3,3 et 3,094 V, 16 µF donnent 54,9 µs. Pour 2 ms, C ≥ I × t / ΔV donne [583 µF au minimum](maintien.csv), hors ESR. Le délai programmé du PMIC ne démontre ni ce maintien ni celui des sorties analogiques. Tester en priorité une alerte en amont et une inhibition immédiate des signaux. Ne pas retarder la coupure de sécurité pour prolonger le fonctionnement.

## Reproduction

Exécuter python3 variantes.py puis les deux fichiers .cir avec LTspice 26.2.1 en mode batch. Utiliser les modèles locaux H48 dans le dossier du banc. Empreintes SHA-256 des fichiers utilisés

- h48sw.lib (TPS22917_TRANS adapté) `28e1f37410545013c0c55a2cbeebf688b1e776a76c5b67d316beaf8abe27e260`
- TLV75515P_TRANS.lib `da29f863afa4b2319a1597f9700053a7df002e03bdbac7741534891d4acb0197`

Les journaux conservés permettent de rejouer python3 -B controle.py puis python3 coins.py sans les modèles. Essais nominaux avec charges de substitution. Ni les protections internes du capteur, ni les bus, ni les dispersions thermiques du montage, ni la dynamique réelle de l’AXP2101 ne sont qualifiés.
