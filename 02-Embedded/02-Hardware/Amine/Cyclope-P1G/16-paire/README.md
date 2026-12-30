# F9 et F7 · USB de maintenance et ESD

**Retenir pour le banc la carte [KiCad](KiCad/P1A.kicad_pro) du lot 16.** Le nom P1A maintient les liens du projet témoin. Géométrie mécanique et composants identiques au lot 07. DRC, continuité et parité passent. Les dix anomalies ERC du circuit AXP restent à instruire.

## De la broche au récepteur

[Mesures](mesures.csv) compare le lot 07 (0) et la reprise (1). Pour chaque départ A ou B de J1, suivre le plus court chemin sur les axes des pistes en mm jusqu’à R19 ou R20, puis ajouter DP ou DM jusqu’à U4. Les transitions verticales, les plages et le corps de la résistance sont exclus. Additionner tout le cuivre compterait aussi les dérivations. Les deux côtés du connecteur restent physiquement reliés quelle que soit la fiche.

| Grandeur | Avant | Après |
|---|---:|---:|
| DM entre R20 et U4 en mm | 14,49 | 5,74 |
| Écart absolu des chemins depuis A en mm | 12,21 | 3,54 |
| Écart absolu des chemins depuis B en mm | 8,86 | 0,18 |
| Vias carte | 173 | 171 |
| Dérivation depuis B7 vers D2 en mm | 7,19 | 6,73 |

Le retour des deux segments côté ESP est continu en projection sur In1, échantillonné tous les 20 µm au plus. En amont il reste 3,97 et 1,71 mm de cuivre projeté hors du plan, anti-pastilles comprises. La projection ne mesure ni les champs, ni les boucles. La permutation D1/D2 essayée a été abandonnée car elle imposait un retour commun allongé ou un nouveau perçage sous C10 dans les implantations étudiées. La version retenue conserve les retours du lot 07. Le contrôle par intersection perçage/plage retrouve uniquement le via commun sous U1 et D3.

## Lire la simulation

Les 72 essais [LTspice](paire.cir) comparent la sensibilité de deux lignes indépendantes sans pertes. Fronts complémentaires, source 23 Ω, résistances série 22 Ω, charges d’étude 45 Ω, propagation supposée 6 ps/mm. Impédances de ligne 35, 45 ou 60 Ω, capacités de via regroupées 0,2 ou 0,6 pF, TVS 0,5 pF. À mi-amplitude, le décalage moyen sur 36 combinaisons par carte passe de 52 à 13 ps, le maximum de 69,6 à 28,3 ps. Ce modèle omet les branches TVS distribuées et les réflexions du câble réel. Il ne chiffre donc pas le gain ESD du raccourcissement de la dérivation.

Rejouer python3 router.py, python3 mesurer.py, kicad-cli sch erc -o erc.rpt KiCad/P1A.kicad_sch, LTspice en batch sur paire.cir puis python3 controle.py. KiCad 9 peut émettre des avertissements de libération mémoire SWIG. Contrôler systématiquement la date des rapports et le code retour. Exiger un empilage fabricant et un calcul de champ sur In2 avant de conclure sur les 90 Ω différentiels. Mesurer sur câble dans les deux sens et reprendre les décharges du lot 02. Voir [guide Espressif](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html) et [traitement des vias JLCPCB](https://jlcpcb.com/help/article/pcb-via-covering).
