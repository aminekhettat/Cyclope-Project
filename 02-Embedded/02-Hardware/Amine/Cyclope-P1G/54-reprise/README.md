# 54 · Reprise de charge et alimentation du comparateur

**Retenir 54 pour les essais de reprise sur émulateur après revue de sécurité.** Le pont supplémentaire réduit la tension du LM393LV et permet de relever le seuil de coupure de U2. Le témoin [52B](../52-retours/README.md) reste utile pour la comparaison. La variante 54 reste interdite de fabrication et de port. Les commandes de U2 restent exposées aux surtensions du [lot 53](../53-entree/README.md).

[Projet KiCad](KiCad/Reprise/Principal.kicad_pro) · [Schéma](Schema.pdf) · [Assemblage](Cyclope-Reprise.blend) · [Sondes](Points.html) · [Nomenclature des trois cartes](ensemble.csv) · [Mesures](bilan.txt)

## 1. Choix de conception

|Repère|Évolution de 52B vers 54|Raison|
|---|---|---|
|R17|34,8 kΩ → 39,2 kΩ à 0,1 %, [C723512](https://jlcpcb.com/partdetail/C723512)|Permettre au seuil descendant de dépasser 5,25 V. Ne jamais faire ce changement seul sur 52B.|
|R123|1 kΩ [C11702](https://jlcpcb.com/partdetail/C11702) de VBUS à VCOMP|Réduire la tension en formant un pont avec R124.|
|R124|5,1 kΩ [C25905](https://jlcpcb.com/partdetail/C25905) de VCOMP à la masse|Fixer le rapport à vide et décharger C106.|
|U103.8, C106.1 et R117.1|Alimentation commune VCOMP|En cas de coupure de R123, le rappel de grille perd lui aussi son alimentation. Vérifier les retours parasites.|
|U4, J2, U101, U103|ESP32-S3, interface OV3660, BQ24074 et LM393LV conservés|Aucune modification de brochage logiciel.|

Les deux ajouts réutilisent des références déjà sur la carte. Le [relevé JLCPCB](catalogue.csv) indique les quatre références de la modification en stock, dont [U103](https://jlcpcb.com/partdetail/C3659248). Les versions [TLV1702AIDGKR](https://jlcpcb.com/partdetail/C2870937) et [TLV1702AQDGKRQ1](https://jlcpcb.com/partdetail/C130036) étaient indisponibles. Elles ont été écartées au stade de l'approvisionnement. Aucun remplacement fonctionnel n'est présumé. L'écart entre les prix unitaires hauts relevés vaut environ 0,003 USD par produit hors assemblage, sans engagement sur le stock. La [liste globale](ensemble.csv) passe à 176 composants codifiés pour 58 références. Les autres stocks historiques restent à actualiser.

## 2. Calcul à refaire par les élèves

À vide, VCOMP = VBUS × 5,1 / 6,1. À 6,05 V, même en prenant 0,99 kΩ en haut et 5,151 kΩ en bas, on trouve 5,075 V environ. Cette borne suppose un retour de masse intact, aucune injection et des charges qui absorbent du courant. Le pont seul consomme 0,82 mA à 5 V, soit environ 4,1 mW sur USB. Avec une résistance de Thévenin de 836 Ω, 100 µA consommés abaissent la tension d'environ 84 mV. C106 de 100 nF donne une constante de temps de 84 µs à vide. Une impulsion plus longue peut donc dépasser la tension permise.

Le [LM393LV de TI, §5.1, §5.3 et caractéristiques du double comparateur](https://www.ti.com/lit/ds/symlink/lm393lv.pdf) accepte 1,65 à 5,5 V en service et 6 V en maximum absolu. L’hypothèse de 100 µA vient de deux voies à 50 µA, sortie basse sans charge aux tensions spécifiées. Elle ne borne pas tous les états dynamiques. La grille de Q101 a son propre pont. Vérifier le courant réellement absorbé sur CE_N et la tension de grille suffisante à froid. Ne pas utiliser le seuil du MOS comme garantie de conduction.

## 3. Vérification en cycle en V

|Fonction et essai|Résultat LTspice 26.2.1|Limite et décision|
|---|---|---|
|F1, IN18 · [32 cas de reprise](reprise54.csv)|Après le défaut simulé, reprise dans les 24 cas entre 4,75 et 5,25 V. À 5,50 V, 7 cas sur 8 restent bloqués.|Modèle hystérétique du [TPS25947](https://www.ti.com/lit/ds/symlink/tps25947.pdf). Le seuil descendant simulé minimal de 5,281 V ne laisse que 31 mV. Vérifier température, vieillissement, ondulation et domaine des sources.|
|F1 et F5 · [576 cas thermiques](thermique54.csv)|36/36 autorisations en état normal à 245 ms. 36/36 inhibitions finales pour chacun des états chaud, froid et TS nul. Lors d'un passage à chaud, durée cumulée de CE_N bas après événement jusqu'à 8,44 ms.|Le modèle impose TS. Il ne prouve ni le maintien de la polarisation par U101 ni le courant réel dans le pack. Une fuite de 10 kΩ de VBUS à GATE laisse 8/36 cas autorisés à la fin de l'événement.|
|F5 et F9 · [240 excursions aval](marge54.csv)|À partir de 4,4 V, pic VCOMP de 4,975 V pour 6,05 V pendant 100 µs. À 9 V pendant 100 µs, dépassement de 6 V dans 16/16 cas. À 20 V pendant 10 µs, 8/16 cas dépassent 6 V.|Défauts injectés **après** U2. La simulation ne dit pas si U2 transmet ces impulsions. Le modèle linéaire perd sa validité après franchissement des limites. Ne pas appliquer ces tensions sur la carte.|

Le [banc thermique](thermique54.cir) fait varier VBUS, SYS, la qualité de C105 et trois seuils de grille. Les modes 6 à 9, rupture de R120, sortie ouverte, court-circuit de Q101 et rupture de R101, restent dangereux. R123 ouverte ou R124 en court-circuit maintiennent l'inhibition dans les 72 cas correspondants avec l'hypothèse d'absence de retour parasite. R124 ouverte donne jusqu'à 5,832 V et R123 en court-circuit jusqu'à 6,05 V. Aucun état de sortie n'est garanti dans ces conditions. Le [banc des excursions](marge54.cir) croise les extrêmes opposés à 1 %, le courant de repos, 40 et 100 nF, deux positions du comparateur et trois durées. Les 80 mΩ et 15 nH sont des hypothèses globales. Ces trois bancs ne modélisent ni une décharge IEC 61000-4-2 ni un réveil de l'ESP32-S3.

## 4. Cuivre, boîtier et contrôles

- [ERC](Reprise-erc.rpt), [DRC et parité](Reprise-drc.rpt) sous KiCad 9.0.8 sans erreur ni connexion ouverte. Le drapeau VCOMP identifie l'alimentation par R123 pour ERC. Le [contrôle de netlist](controle.py) vérifie séparément le raccordement des deux résistances, des charges et les seize signaux caméra.
- [Géométrie](geometrie.csv) sur huit couches, 1 mm, 305 vias dont 75 dans les plages. Conserver l'exigence de remplissage et de métallisation de surface du [lot 37](../37-donnees/README.md). Valider la fabrication avec le fournisseur. La branche de mesure vers TP10 et celle de R123 utilisent 0,10 mm. La liaison VBUS refaite sur In2 reste à 0,24 mm. VCOMP totalise 25,60 mm de pistes ramifiées. Une rupture distante de R124 peut faire monter VCOMP. Rapprocher R124 de R123 lors du prochain placement.
- Les [24 accès](sondes.csv) incluent TP10 et TP41 déplacés. Remplacer le plan du gabarit pour cette version. [Blender](contacts.csv) retrouve uniquement le contact prévu de U4 avec la réserve thermique. Ce contrôle par enveloppes ne prouve ni l'étanchéité, ni la résistance vibratoire, ni la température de contact.

Avant toute fermeture IN16 à IN19, caractériser sur charge fictive les dérivations de VBUS, les tensions de U2.1, U2.2, U2.5, U103.8, TS, CE_N, GATE, RUN et le courant du chargeur. Vérifier la reprise après défaut admissible, l'absence de reprise à chaud et le maintien de l'arrêt lors du branchement. Étudier les ruptures par émulation avec butées de tension et de courant. Aucun essai destructif sur cellule ou appareil porté.

## 5. Reproduction

Depuis ce dossier, utiliser KiCad 9 et ses bibliothèques standard. Le premier script reconstruit sur copie de 52B avec les [tronçons retenus](liaisons.txt). Les suivants contrôlent les fichiers archivés. Pour le catalogue, placer les pages publiques de la colonne source dans un répertoire sous leur code puis passer ce répertoire à catalogue.py.

```bash
bash verifier.sh "$(mktemp -d)"
python3 controle.py
python3 mesurer.py
python3 fabrication.py
python3 carte.py
python3 enveloppes.py
blender -b ../24-detrompage/Cyclope-Verrou.blend --python-exit-code 1 --python assemblage.py
```

Calculer reprise54.cir, thermique54.cir et marge54.cir sous LTspice puis lancer python3 essais.py. Les journaux complets sont conservés avec les circuits.
