# Cyclope Gen3 · H275 · Décisions et conditions de reprise

**Conserver la monocarte H227 comme référence. Fabrication et mise sous tension bloquées.** Le nombre de connexions restantes est nul. Les écarts de cuivre, le séquencement caméra, la thermique et la masse empêchent la libération. Les travaux H269 à H274 corrigent des calculs et des bancs. Le PCB et les règles restent inchangés.

## Contrôle des cartes

Le [tableau des contrôles](Controles.csv) recoupe les 37 rapports DRC et 13 rapports ERC conservés. [Traçabilité des fichiers](Empreintes.csv) et [ventilation des écarts](Familles.csv). Cette relecture ne relance pas KiCad. Les rapports du projet et des profils Druid sont indépendants. Ne pas additionner leurs compteurs.

| Carte | Vias | DRC projet | JLCPCB erreurs + avertissements | PCBWay erreurs + avertissements | ERC / ouverts / parité |
|---|---:|---:|---:|---:|---:|
| H155 | 319 | 108 | non relu | non relu | 0 / 0 / 0 |
| H227, V1, V2 ou H263, chacune | 318 | 96 | 431 + 535 | 281 + 451 | 0 / 0 / 0 |
| H244 | 318 | 96 | 431 + 512 | 281 + 428 | 0 / 0 / 0 |

Les quatre placements de [H237](../237-placements/README.md) et les trois essais de [H238](../238-druid/README.md) gardent également 96 erreurs projet chacun. Aucun des 37 rapports DRC ne passe le critère de zéro écart. H244 réduit uniquement le nombre d’avertissements sur ces deux profils. Pour H227, les 96 erreurs projet regroupent 45 espacements, 22 distances au bord et 29 largeurs de piste. Le [classement de fabricabilité H230](../230-fabricabilite/README.md) distingue les capacités publiées et les points nécessitant confirmation. Un profil de règles ne vaut pas validation de l’empilage.

## Ce qui conditionne la suite

1. **Conversion et reset.** La [correction du trajet radio](../271-banc/README.md) ramène la résistance calculée en J chaud de 176,04 à 114,76 mΩ. La différence de 21,75 mV à 355 mA corrige une erreur de référence de masse. Ne pas l’ajouter aux tensions transitoires déjà publiées. Attendre le témoin corrigé avant de classer les essais de régulation. [H272](../272-feedback/README.md) laisse 47,24 mV de garde à U81 en PWM statique. Le passage en PFM, le premier cycle et les entrées de reset restent à qualifier. Sur le modèle de premier cycle à 4,4 V et coupure en 5 ns, les pics avec pertes de cuivre atteignent 6,175 V sur H227, 6,032 V sur V1 et 6,034 V sur V2. Les [fronts de H273](../273-fronts/README.md) et les [pertes de H274](../274-amortissement/README.md) imposent une mesure au boîtier de U3 avant de décider du placement. Le profil de cuivre J est une hypothèse de calcul.
2. **Caméra et nappe.** Sur [H236](../236-marge-io/README.md), il manque 4,223 mV à DOVDD dans le cas J sans émission face au critère 2,705 V. La [pointe de H262](../262-pointe/README.md) franchit 2,700 V en 0,378 µs dans le scénario de surcharge. Relever simultanément les deux extrémités de nappe, la masse, les trois rails et leurs courants. [H263](../263-adc/README.md) conserve les deux mesures amont. Elles ne détectent pas un interrupteur ouvert. L’arbitrage sur la surveillance aval et la protection indépendante contre un court-circuit de U153 reste nécessaire avant tout changement de schéma.
3. **Séparation capture et émission.** En J à 140 mΩ, le gain maximal calculé sur le cycle vaut 68,68 mV. Pour en conserver la moitié, la charge résiduelle mixte du modèle doit rester sous [63,68 mA](../268-residuel/README.md). À 3,45 V à vide et 400 mΩ, le report de la radio ne suffit pas. Vérifier la première trame après reprise, les émissions autonomes et les deux heures d’usage. Aucune hypothèse de mise en veille ne clôt le défaut de tension en capture.
4. **Protections et fabrication.** Maintenir les protections d’entrée, la limitation du courant de charge et l’interdiction des retours dangereux. Recouper les [27 trajets](../232-courant/README.md) avec le cuivre fini garanti, puis lever les erreurs du projet et du profil applicable sans affaiblir les règles. Les essais ESD, de défauts et de branchement USB restent obligatoires pour la décision.
5. **Boîtier, température et masse.** Le scénario X5.5 dépasse le gabarit d’origine de 5,5 × 1 × 1 mm. Avec plaque compacte, pack de 23 g hors faisceau et cuivre interne nominal de 18 µm, les scénarios hauts donnent [51,055 à 51,603 g](../267-masse/README.md). La limite de 50 g est dépassée. Le point local calculé atteint 41,06 °C à 35 °C ambiants. Vérifier le même assemblage pour la masse, les températures, le montage tactile, la tenue aux vibrations et l’étanchéité. Aucun agrandissement validé.

## AMDEC et preuves

Le [registre](Registre.csv) consolide 295 lignes de [96 fichiers AMDEC](Sources.csv) entre H156 et H274. Les 269 observations historiques de H261 sont toutes retrouvées. Après fusion des lignes identiques, 289 observations portent le statut ouvert et deux concernent des corrections ou contrôles numériques. Plusieurs lignes peuvent concerner une même défaillance. Aucun résultat de simulation ne vaut clôture d’un risque matériel.

Reproduire la relecture depuis ce dossier sous environnement jetable à basse priorité avec `python3 cpu.py registre python3 registre.py` puis `python3 cpu.py rapports python3 controles.py`. Les empreintes des cartes et DRC de H261 sont comparées aux archives. La copie H263 est comparée à H227 après normalisation des valeurs de pont. Ses empreintes sont enregistrées au moment de la relecture. [Suivi CPU](ChargeCPU.csv).
