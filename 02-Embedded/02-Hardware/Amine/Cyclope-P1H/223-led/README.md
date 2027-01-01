# H223 · Renfort des pistes du voyant de charge

**Retenir la copie [Voyant](Voyant/Cyclope.kicad_pro) pour la suite des contrôles de routage.** Le DRC de référence passe de 106 à 97 écarts. La copie diffère de [H164](../164-diodes/README.md) par neuf lignes de largeur dans le fichier PCB, sans autre modification. La sérigraphie garde l’identifiant historique. Identifier la variante par son dossier.

## Sélection et contrôles

Le [diagnostic](Candidats.csv) évalue les douze tronçons de 0,11 mm sur CHGLED au dos et VRTC au recto. Quatre tronçons de CHGLED et cinq de VRTC passent à 0,13 mm. Deux près de D6 et un près de C110 restent à 0,11 mm. Leur élargissement direct laisserait moins de 0,14 mm aux pastilles. Le [journal CPU](ChargeCPU.csv) conserve les deux premiers arrêts du diagnostic. Le décompte initial de onze a été corrigé à douze en vérifiant les identifiants KiCad.

| Contrôle | H164 | H223 |
|---|---:|---:|
| [Référence](reference.json), largeurs | 39 | 30 |
| Isolements | 45 | 45 |
| Retraits au bord | 22 | 22 |
| [Expérimental](experimental.json), [0,1016](1016.json), [0,11](110.json), [0,11 avec bord 0,30](030.json) | 0 | 0 |
| [ERC](erc.json), parité et connexions restantes | 0 | 0 |

La [vérification](verifier.py) compare les identifiants des écarts. Seuls les neuf écarts de largeur ciblés disparaissent. Les 166 implantations et les 318 vias restent identiques. Les plans et les autres réseaux de puissance sont inchangés. Les [surfaces](Surfaces.csv) donnent 0,020 mg de cuivre en plus. Le cas haut reste à 55,561 g face à 50 g.

## Conséquence électrique

À 20 °C et au pas de 20 µm, CHGLED passe de [173,829](164-CHGLED-0.02.csv) à [172,689 mΩ](223-CHGLED-0.02.csv). VRTC passe de [352,192](164-VRTC-0.02.csv) à [351,341 mΩ](223-VRTC-0.02.csv). Au pas de 40 µm, la chute cumulée sur ces deux trajets diminue de 3,08 µV à 1,3 mA et 70 °C. Le bénéfice recherché est la largeur de fabrication. Le [tableau des 27 trajets](Trajets.csv) reporte les valeurs H164 pour les réseaux inchangés et les nouvelles extractions pour les deux autres. Aucun gain d’autonomie revendiqué.

Reproduction sous jetable.py à priorité basse avec `bash suite.sh`, `bash resistance.sh`, `python3 cpu.py verifier python3 verifier.py` puis `python3 cpu.py bilan python3 bilan.py`. [AMDEC](AMDEC.csv) ouverte. Aucune mise en fabrication.
