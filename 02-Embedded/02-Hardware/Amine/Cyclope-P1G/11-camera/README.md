# 11 · F3 · Alimentations du capteur et défaillance du régulateur

**Révision 11b** · Retour de R6 rétabli vers GND et commande caméra renommée CAM_REQ. Pour les essais de haute impédance, utiliser [les bancs filtrés](../25-interfaces/README.md).

**Préférence conditionnelle pour le cœur interne, en logique 1,8 V.** Le [module IADIY](https://www.iadiy.com/dvp-esp32-camera-module-ov3660) propose 1,8 ou 2,8 V sur les E/S et une disposition de broches personnalisable. Demander le plan de la variante exacte, l’orientation du contact 1, la fonction de J2.10, la tension de J2.11, les composants déjà présents et la séquence validée. La documentation préliminaire du circuit nu ne suffit pas pour connecter le module.

|Banc KiCad isolé|Nomenclature|Contrôle après génération|
|---|---|---|
|[Cœur externe et VIO 1,8 V](VIO18.pdf)|[Liste](bom-VIO18.csv)|[ERC](VIO18-erc.rpt), 58 broches raccordées|
|[Cœur externe et VIO 2,8 V](VIO28.pdf)|[Liste](bom-VIO28.csv)|[ERC](VIO28-erc.rpt), 58 broches raccordées|
|[Cœur interne et VIO 1,8 V](Interne.pdf)|[Liste](bom-Interne.csv)|[ERC](Interne-erc.rpt), 46 broches raccordées|

## Montée et arrêt

Les repères sont locaux aux bancs. J1 reçoit un séquenceur externe et J2 les charges fictives. Les résistances maintiennent les commandes basses à vide. Le [TPS2553DBVR-1](https://jlcpcb.com/partdetail/TexasInstruments-TPS2553DBVR1/C111738) limite le courant commun puis coupe sur défaut prolongé. Le suffixe -1 est nécessaire pour la mémorisation. Conserver un arrêt système indépendant lors des coupures de V33. Les [TLV755P](https://www.ti.com/lit/ds/symlink/tlv755p.pdf) imposent les tensions fixes. Codes JLCPCB [1,8 V](https://jlcpcb.com/partdetail/TexasInstruments-TLV75518PDBVR/C2877863), [2,8 V](https://jlcpcb.com/partdetail/TexasInstruments-TLV75528PDBVR/C2868951) et [1,5 V](https://jlcpcb.com/partdetail/TLV75515PDBVR/C2867152).

D’après les [§2.4.1 et 2.4.2 de la fiche OV3660](https://core-electronics.com.au/attachments/localcontent/2c067b2856a6ecd6a84d05cd289e449a_191824666f7.pdf#page=26), stabiliser VIO puis AVDD, puis le cœur s’il est externe. PWDN haut, RESETB bas. Le banc démarre chaque rail à 3 ms d’intervalle. Avant de baisser PWDN, contrôler la stabilité du dernier rail pendant au moins 5 ms. Libérer RESETB après PWDN, puis attendre au moins 20 ms et assurer au moins 2 ms de XCLK avant accès SCCB. Revenir au repos et isoler les E/S avant de couper les rails dans l’ordre inverse. Les délais numériques, la surveillance et l’isolation restent à intégrer.

## Interpréter les mesures

Le [tableau 8-3](https://core-electronics.com.au/attachments/localcontent/2c067b2856a6ecd6a84d05cd289e449a_191824666f7.pdf#page=154) indique typiquement 28 mA en analogique, 64 mA au cœur externe, 4 ou 6 mA en logique. Avec cœur interne, compter 70 mA sur la logique et 28 mA sur l’analogique. Les multiplicateurs 1,5 et 2 explorent la marge. Ce ne sont pas des maxima constructeur.

- [96 démarrages à trois rails](sequence.csv) et [48 à deux rails](interne.csv). V33 de 3 à 3,45 V, précision statique ±1 %, sorties effectives de 1,1 ou 2,64 µF, rampes de 1,2 ou 0,25 ms. La montée respecte l’ordre à 90 % et la descente à 0,2 V. Minima calculés de 1,466 V pour le cœur externe, 2,658 V pour AVDD et 1,761 V pour VIO interne. Le calcul déduit forfaitairement 135 mΩ × 250 mA au commutateur et applique une enveloppe de chute LDO à 500 mA. Il ignore les inductances de nappe, la réponse des boucles et la tenue réelle au décrochage. Les 3 V d’entrée ne garantissent pas la précision nominale du 2,8 V.
- [32 répétitions à pas maximal de 1 µs](fin.csv) au lieu de 10 µs à charge ×1,5. Variation maximale de demande inférieure à 0,1 mA. Le courant de démarrage dépend du modèle de rampe. La commutation précède la rampe et les charges sont progressives.
- D’après les [équations 1 à 3 du TPS2553-1](https://www.ti.com/lit/ds/symlink/tps2553-1.pdf), les seuils bas calculés à ±1 % sont 109, 157 et 232 mA pour 210, 147 et 100 kΩ. Les pointes atteignent 212 mA en externe et 226 mA en interne. R3 de 100 kΩ laisse seulement 6 mA environ dans le pire cas interne hors courant propre et incertitudes. Mesurer les appels et le signal FAULT_N. Revoir la valeur après mesures.
- [36 simulations de défaut](defaut.csv). Les neuf courts-circuits de sortie persistants entraînent une coupure imposée par le modèle après 3 à 11 ms. Avec 100 kΩ, jusqu’à 11,1 mJ sont fournis par la source sur la fenêtre étudiée, hors décharge des condensateurs et premier pic. Un court-circuit de 1 ms échappe au verrouillage dans les neuf cas. Enfin, si le transistor série du LDO cœur se met en court-circuit, le modèle conserve une charge de 98 mA. Aucune des neuf variantes ne coupe et le cœur suit 3,3 V, au-delà de 1,575 V. Ce contre-exemple invalide la protection par surintensité seule. Le courant et les dégâts réels en surtension ne sont pas prédits.

Le cœur interne retire ce trajet de panne sur la carte si le module le permet. Il reste à protéger la logique et l’analogique. Conserver N4, N5, T9 et les risques de capture ouverts. Sur banc, mesurer séparément l’énergie aval, le délai de coupure, la décharge, les courants de retour et les transitoires sur chaque broche. Ne jamais injecter ces défauts sur un capteur.

## Reproduire

Exécuter python3 schema.py avec KiCad 9 puis python3 interne.py. Rejouer les quatre .cir avec LTspice -b et exécuter python3 verifier.py. Chaque variante dispose d’un projet séparé sous KiCad. Le fichier fin.cir répète le cas intermédiaire de sequence.cir. Les scénarios de défaut sont un modèle de comportement imposé, sans macromodèle constructeur.
