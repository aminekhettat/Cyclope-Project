# H222 · Décision sur le cuivre et le commutateur caméra

**Conserver [H164 Renfort](../164-diodes/Renfort/Cyclope.kicad_pro), cuivre interne 18 µm et TPS22917, comme référence d’essai.** Aucun choix de fabrication validé. Le changement de cuivre apporte un gain réel en service mais aggrave deux scénarios de panne et le bilan de masse.

| Critère | Résultat et décision |
|---|---|
| Distribution | [27 trajets H217](../217-epaisseur/Comparaison.csv). À 35 µm internes, la boucle du port pack passe de 74,565 à 51,229 mΩ à 20 °C. Pour une boucle caméra symétrique de 40 mΩ, 144 cas statiques sur 144 respectent la garde IO contre 66 avec 18 µm. |
| Fabrication | [H218](../218-percages/README.md) mesure les jeux internes sur les 336 ouvertures physiques. Les 318 vias restent inchangés. Neuf trous thermiques de U4 se trouvent à environ 0,3005 mm du plan V33. Confirmer l’acceptation, la métallisation et l’empilage 1 mm. Le seul cuivre ajouté pèse 0,216 g, alors que le cas haut dépasse déjà 50 g. |
| Nappe | [H219](../219-fronts/README.md) confirme 2,706150 V sous LTspice au courant moyen d’horloge. À 24 MHz et demi-découplage, le calcul RC passe de +153 à −809 µV de garde selon le retour. |
| Défaut | [H220](../220-defaut/README.md) donne 20 dépassements sur 54 avec 35 µm contre 18 à 18 µm dans le cas chargé à 1,50 V initial. L’observation à 250 µs manquerait ces pics. |
| Commutateur | [H221](../221-commutation/README.md) donne la frontière entre 124 et 125 mΩ à chaud en symétrique sur H164. Les alternatives comparées ne permettent pas de garantir simultanément la chute et les fonctions de protection dans les conditions étudiées. |

**Reprise.** Obtenir les résistances séparées de la nappe et de J2, la borne de U151 à la tension réelle et la tenue tension-durée du module. Les arbitrages de [H216](../216-bilan/README.md) restent nécessaires. Conserver les protections et les originaux. Les [contrôles H205](../205-decision/README.md) restent ceux de la géométrie inchangée. Aucun nouveau DRC sur un empilage 35 µm n’est revendiqué. La qualification thermique, l’antenne, les essais ESD, la conformité de fabrication et les 50 g restent ouverts.

Le [registre](Registre.csv) consolide 209 observations historiques ouvertes dont 112 en F3. L’[audit](audit.py) vérifie les calculs, l’empreinte du banc LTspice et les liens jusqu’à H221. Sous jetable.py à priorité basse, utiliser `python3 cpu.py audit python3 audit.py` puis `python3 cpu.py registre python3 registre.py`. [Journal CPU](ChargeCPU.csv). Le journal H175 reste en cours et les traces sont conservées.
