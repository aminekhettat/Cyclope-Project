# H161 · Retrait de 0,30 mm au bord de carte

[Copie Bord](Bord/Cyclope.kicad_pro) issue de [H160 Renfort](../160-sections/README.md). La sérigraphie porte encore le marquage H156. Ne pas utiliser ces fichiers pour fabriquer ou alimenter une carte.

## Géométrie

Les pistes VRTC sur In2 et CHGLED au dos passaient à 0,25 mm du bord. Le retrait visé est de 0,30 mm, avec 0,11 mm au minimum entre les pistes du passage H159. Le reste des règles du projet est conservé. Le profil de référence exige toujours 0,50 mm au bord.

La [carte des obstacles](Etendu.csv) explique le blocage côté R22. Entre le bord à y = 63 mm et la pastille à y = 63,575 mm, une piste de 0,13 mm à 0,30 mm du bord laisse 0,145 mm. Il manque 5 µm pour respecter l’isolement de 0,15 mm. Deux solutions ont été contrôlées.

| Configuration | H160 | [Fixe](Fixe/Cyclope.kicad_pro) | [Bord](Bord/Cyclope.kicad_pro) |
|---|---:|---:|---:|
| Positions identiques à H160 | 166 | 166 | 165 |
| Largeur CHGLED au droit de R22 | 0,13 mm | 0,12 mm | 0,13 mm |
| Jeu local piste et pastille | 0,195 mm | 0,150 mm | 0,160 mm |
| Retrait minimal | 0,25 mm | 0,30 mm | 0,30 mm |
| DRC de référence | 106 | [107](temoins/reference.json) | [106](reference.json) |
| DRC expérimental avec jeux 0,11 et retrait 0,30 | échec géométrique | [0](temoins/030.json) | [0](030.json) |

La solution Bord avance uniquement R22 de 15 µm vers l’intérieur, de (92,145, 64,355) à (92,145, 64,370) mm au dos. Garder la version Fixe comme témoin. La piste plus fine ajoute un écart de largeur et laisse un jeu exactement à la limite. Seule Bord fait l’objet des recalculs électriques complets de ce dossier.

Les [57 objets modifiés ou ajoutés](Modifications.csv) comprennent sept vias déplacés et quatre raccords supplémentaires de DOVDD. Le premier essai [A](A030.json) dégage les points de passage mais crée six écarts, dont deux entre trous et cuivre. Le [second essai](B030.json) limite les décalages de DOVDD à deux zones et conserve deux écarts autour du via SIO_D. Repositionner ce dernier de 15 µm en x et de 32,5 µm en y résout les deux. TS reste à sa place. Les 319 vias et leurs dimensions sont conservés, dont 68 GND et 28 V33. [Gain par réseau](Vias.csv) nul. Le contour, les quatre couches et l’épaisseur de 1 mm sont inchangés.

## Contrôles KiCad

[ERC](erc.json), connexions restantes, divergences schéma et PCB et erreurs d’empreintes à zéro. Les [106 écarts de référence](reference.json) comprennent 39 largeurs, 45 jeux et 22 retraits. Les profils [expérimental H155](experimental.json), [quatre mil](1016.json) et [0,11 mm](110.json) ne signalent aucun écart. Le [profil 030](030.json) resserre en plus les deux retraits à 0,30 mm sur une copie temporaire. Aucun assouplissement des règles dans les projets. La cible de retrait est atteinte sans réserve supplémentaire. Demander la qualification des tolérances de détourage et de gravure suivant les [hypothèses de procédé](../156-distribution/Procede.md).

## Décision et effets électriques

**Retenir Bord pour la suite des études.** La [comparaison](comparer.py) retrouve les mêmes objets en écart au profil initial et le même verdict pour chacun des [144 scénarios](Marges.csv) et des [216 configurations de nappe](Domaine.csv). Les critères simples passent dans 21 cas sur 144, contre 15 sur H155. Avec garde IO, 62 cas passent à 40 mΩ et 42 à 80 mΩ sur 216 comme sur H160. Le contrôle amont de H157 reste plus restrictif au coin bas.

- [Extraction multicouche](Ecarts.csv) à 20 °C après remplissage. AL1 passe de 128,71 à 128,61 mΩ. La chute calculée à 100 mA et 70 °C vaut 15,39 mV. À 1,3 mA, VRTC et CHGLED perdent respectivement 0,548 et 0,270 mV à chaud. Les références LED de H160 proviennent de H156 sur cuivre inchangé, avec un pas de 40 µm contre 20 µm ici. Le faible écart est du même ordre que la sensibilité au maillage. Ne pas le créditer comme gain.
- [Plans recalculés](Convergence.csv). Le retour pack passe de 12,2893 à 12,2887 mΩ. Le trajet 3,3 V vers le WROOM passe de 52,061 à 52,071 mΩ. L’écart maximal de dissipation V33 reste inférieur à 0,0025 mW. La variation de tension IO reste inférieure à 0,023 mV, contre 0,149 mV d’écart maximal entre maillages sur les tensions simulées. Ce calcul ne prédit pas la température de contact.
- [Banc LTspice](R161.cir), [journal](R161.txt) et [contre-calcul](Recoupement.csv). Au plateau Fiche, la tension IO minimale vaut 2,70325 V, le cœur 1,47860 V, l’analogique 2,69878 V et le WROOM 3,08347 V. Il manque toujours 1,75 mV sur IO pour la garde exploratoire de 5 mV. Les [défauts forcés de H160](../160-sections/Chronologie.md) restent des résultats de H160. Seul le plateau a été rejoué ici.
- [Projection des axes](References.csv) hors pastilles sur les plans adjacents. La longueur hors plan et hors voisinage immédiat des vias diminue de 0,028 mm pour SIO_D. Elle ne s’allonge pour aucun des signaux contrôlés. Les lacunes USB_DP et USB_DM restent de 29,77 et 7,42 mm. La zone interdite de l’antenne U4 reste distante de 0,05 mm du contour en projection. Cela ne qualifie ni impédance, ni rayonnement, ni proximité de la pince.
- [Masse différentielle calculée](Masse.csv). Le cuivre retranche environ 0,034 mg par rapport à H160, effet négligeable. Le pire cas reste de 55,559 g. Aucun accès utilisateur déplacé. Pas de nouvel essai mécanique 3D. [Risques complémentaires](AMDEC.csv).

## Reproduction

Dans une copie de travail sans matrices 161 préexistantes, utiliser jetable.py à priorité basse et exécuter successivement `bash suite.sh`, `bash extraction.sh`, `python3 cpu.py retours python3 retour.py` puis `bash simulation.sh`. Le [journal CPU](ChargeCPU.csv) conserve les admissions et la surveillance. Le premier essai de contrôle mécanique a comparé les objets KiCad par égalité au lieu de leur identité Python. Le contrôle corrigé vérifie explicitement les coordonnées de R22 et la conservation des 165 autres empreintes. L’affinité LTspice est [contrôlée séparément](Affinite.csv).

Pour les témoins, appeler sous le même jetable.py `python3 cpu.py A-carte python3 A.py carte` puis `python3 cpu.py A-030 python3 A.py 030`, de même pour B. Les cartes A et B restent temporaires. Pour la variante Fixe, appeler `fixe.py` via cpu.py dans l’ordre carte, 030, reference, experimental, 1016, 110, erc. Les rapports restent dans temoins.
