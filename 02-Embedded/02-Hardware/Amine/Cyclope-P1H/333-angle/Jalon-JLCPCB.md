# Cyclope Gen3 · H333 · Jalon géométrique du 2 janvier 2027

**Les contrôles de dessin de la cible JLCPCB passent. La fabrication reste bloquée.** La copie [H333](Correction/Cyclope.kicad_pro) est la référence pour les prochains calculs. [H227](../227-sda/Liaisons/Cyclope.kicad_pro) et les témoins sont conservés. Aucun envoi fournisseur.

| Contrôle indépendant | H227 | H333 |
|---|---:|---:|
| [ERC KiCad](test-reports/ERC.json) | 0 | 0 |
| [DRC projet](test-reports/Projet.json) | 96 | 0 |
| Liaisons ouvertes et écarts de parité | 0 | 0 |
| [Profil JLCPCB](test-reports/JLCPCB.json) | 966 | 0 |
| [Profil PCBWay informatif](test-reports/PCBWay.json) | 732 | 131 |

Le projet a éliminé 29 écarts de largeur, 45 d’isolement et 22 au bord. Le profil JLCPCB ne relève plus aucun des six types initiaux, soit 33 signalements d’isolement, 199 d’anneau, 199 de diamètre, 199 de sérigraphie sur pastille, 168 de hauteur et 168 d’épaisseur de texte. Les comptes initiaux à 199 sont plafonnés. Les profils sont indépendants. PCBWay conserve 95 écarts d’anneau et 36 distances entre trous.

Les zones sont remplies. Les [empreintes SHA-256](Empreintes.csv) rattachent la carte, le schéma, les paramètres, les règles Druid 1.2.0 et les quatre rapports à la même révision. [Contrôle du jalon](Jalon.txt) sous KiCad 9.0.8. Les critères projet de H227 restent inchangés. [Recoupement avec les capacités publiées](../320-usb/Fabricabilite.md).

[Contrôles cuivre](README.md) sur 318 vias dont 223 de 0,50 mm et 95 de 0,45 mm. Les perçages restent à 0,20 mm. La masse de In1 reste en une seule composante.

## Décision de revue

1. Recalculer les 27 trajets d’alimentation et de retour sur H333. Confirmer l’empilage réel, les épaisseurs finies et la couverture du via [VBUS près de U1.37](../326-retour/README.md).
2. Reprendre le démarrage et le séquencement caméra, les retours hors tension, les marges de niveau et les temps de propagation. Contrôler les chemins USB et le couplage vers le bus vidéo.
3. Vérifier la dissipation, les jeux, la nappe, la pince, la masse de 50 g au pire cas, l’accès tactile et l’assemblage. Revoir la lisibilité des références une fois les composants montés.
4. Garder les essais physiques ouverts, notamment ESD, autonomie, échauffement, vibrations et étanchéité. Aucun résultat de dessin ne qualifie le prototype en fonctionnement ou la production.
