# H237 · Quatre placements sur copies reroutées

**H227 reste la référence.** Ces fichiers servent à l’étude électrique. Ne pas les utiliser en fabrication. Pour ouvrir une copie dans son contexte, dupliquer le dossier [Liaisons](../227-sda/Liaisons) et remplacer uniquement le PCB de cette duplication par la copie choisie, renommée Cyclope.kicad_pcb. Les schémas, bibliothèques, règles du projet et associations restent ceux de H227.

| Variante | Objectif et intervention | Variation de longueur dessinée | Vias |
|---|---|---:|---:|
| [H227](../227-sda/Liaisons/Cyclope.kicad_pcb) | Référence intacte, 2 478,991 mm | 0 mm | 318 |
| [A](A.kicad_pcb) | Centrer L1 sur U3, rapprocher C7, reprendre les deux nœuds de commutation, VSYS et le retour | +0,344 mm | 318 |
| [B](B.kicad_pcb) | Rapprocher C17 et C18 de J2, reprendre AVDD, DVDD et les deux retours | −0,008 mm | 318 |
| [C](C.kicad_pcb) | Déplacer TP7 sur la face de test pour raccourcir la dérivation PWRON sans transition | −1,900 mm | 318 |
| [D](D.kicad_pcb) | Réunir les trois opérations et remplir les plans ensemble | −1,564 mm | 318 |

Les [longueurs](Reseaux.csv) somment les axes des segments, y compris les portions dans les pastilles. Le trajet électrique des courants dépend aussi des plans et de la mise en parallèle. Le déplacement des composants reste local pour respecter le volume de la monocarte. [Positions](Mouvements.csv). Aucun mouvement du WROOM, des connecteurs, de U3 ni des boutons. J2 et sa nappe restent à leur ancrage. La copie C ne supprime aucun via. [H199](../199-vias/README.md) et [H162](../162-vias/README.md) montrent le coût d’un contournement de CLR2_N. Ne pas retirer les retours du convertisseur et des signaux sans preuve.

## Vérification KiCad

[Cartes et empreintes SHA256](Cartes.csv). KiCad 9.0.8 retrouve sur les cinq cartes exactement les 96 écarts du profil de référence de H227, vérifiés par type, sévérité, description et identifiants des objets. ERC, connexions restantes, parité et DRC expérimental sont à zéro. Les [rapports](test-reports) séparent les deux profils. Le second reprend les règles historiques de H155 en répertoire temporaire. Il ne valide aucun procédé industriel. Les [premiers essais rejetés](test-reports/pilote) documentent notamment le chevauchement de L1 avec U3 et celui de C17 avec J2.

### Règles et exports

- Le [guide TI TPS63802, §12.1 et figure 12-1](https://www.ti.com/lit/ds/symlink/tps63802.pdf#page=28) motive la proximité des condensateurs et les connexions directes. Vérifier également les retours de commande et de puissance, leur jonction près du circuit, la séparation des alimentations et l’éloignement du retour FB des nœuds de commutation. L’essai A conserve le chemin FB et la topologie de masse existante. Il ne revendique pas la conformité intégrale à l’exemple TI.
- La [CLI KiCad 9](https://docs.kicad.org/9.0/en/cli/cli.html) exécute DRC, parité et ERC. Le remplissage des copies est effectué par l’API pcbnew avant sauvegarde. La version installée ne permet pas l’option de remplissage CLI essayée initialement. Les premiers échecs de création SWIG sont conservés dans le journal. Le générateur sérialise désormais les segments avant relecture KiCad.
- [JLCPCB](https://jlcpcb.com/help/article/how-to-generate-gerber-and-drill-files-in-kicad-8) décrit la sortie Gerber et les perçages pour KiCad 8. La [BOM et les centroïdes](https://jlcpcb.com/help/article/how-to-generate-the-bom-and-centroid-file-from-kicad) concernent la pose. [PCBWay](https://www.pcbway.com/helpcenter/generate_gerber/How_to_Export_Gerber__BOM__and_Pick_and_Place_Files_in_KiCad_9_0.html) distingue aussi les sorties carte nue et assemblage sous KiCad 9. Le [module PCBWay](https://www.pcbway.com/blog/News/PCBWay_Plug_In_for_KiCad_3ea6219c.html) inclut un transfert en ligne. Aucun module installé ou invoqué, aucun envoi.
- La [classification H230](../230-fabricabilite/README.md) des mêmes 96 écarts reste applicable. Les 34 jeux internes sous le seuil normal PCBWay en 35 µm imposent confirmation ou correction. Les jeux de sérigraphie au vernis, la découpe et les tolérances finies s’évaluent séparément. Les exports ne constituent pas un profil DRC fournisseur.

Sous jetable.py à priorité basse et avec les dépendances H232, lancer `python3 cpu.py inventaire python3 inventaire.py`, `bash suite.sh H227 A B C D` puis `python3 cpu.py controles python3 verifier.py`. Les copies ne changent aucune règle de H227.
