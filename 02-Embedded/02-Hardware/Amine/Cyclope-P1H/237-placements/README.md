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

## Verdict électrique

**Conserver H227.** La copie D diminue l’inductance estimée de la boucle d’entrée de 8,2 %, avec une hausse de résistance des deux branches LX de 1,0 %. Le changement de placement de la caméra n’apporte pas la marge de tension manquante. Aucun gain de perçage. La copie C raccourcit seulement une dérivation de commande.

| Carte | Entrée U3, nH | Boucle L1, nH | AV / cœur, nH | VSYS au buck, chute max. mV | Perte cuivre des réseaux, mW | LX sur plateau, mW |
|---|---:|---:|---:|---:|---:|---:|
| H227 | 5,326 | 2,938 | 4,996 / 12,829 | 46,502 | 8,998 | 8,230 |
| A | 4,889 | 2,891 | 4,996 / 12,829 | 46,146 | 8,982 | 8,313 |
| B | 5,326 | 2,938 | 4,934 / 12,789 | 46,502 | 8,998 | 8,230 |
| C | 5,326 | 2,938 | 4,996 / 12,829 | 46,502 | 8,998 | 8,230 |
| D | 4,889 | 2,891 | 4,934 / 12,789 | 46,146 | 8,982 | 8,313 |

Les [phases](Phases.csv) rejouent les courants simultanés du cycle Capture_TX sur 200 ms à 3,70 V et 70 °C cuivre pour comparer la géométrie seule. Les pertes somment les puissances signées de tous les ports de chaque réseau. L’essai LX à 1,291 A efficaces sur 100 µs provient d’un autre régime et reste séparé. Le tableau montre J. [Résultats J et P](Comparaison.csv). Pour P, le gain de D sur VSYS vaut 0,352 mV. Une variation de moins de 0,1 mW ne permet pas de déduire une amélioration de température peau ou batterie. Les [alertes thermiques H231](../231-decision/README.md) et les [coupes H235](../235-coupes/README.md) restent applicables.

Les [boucles](Boucles.csv) reprennent la méthode H233. En demi-capacité sur front de 5 ns, le pic estimé à l’entrée U3 passe de 718 à 663 mV pour un budget de 50 mV. À 50 ns il passe de 134 à 138 mV. Le gain dépend donc du front et des mutuelles. Les trajets radio et XCLK ne changent pas. Les pistes DVP, SCCB et USB restent en place, avec les mêmes transitions. Cela ne démontre ni les marges temporelles ni les niveaux à la caméra. Le déplacement des retours de C17 et C18 influe sur le plan commun. Mesurer la tension et le rebond de masse au connecteur et au capteur. Vérifier aussi les cotes, la programmation de pose et les jeux de marquage avant toute reprise. Le nombre de composants et les faces restent inchangés.

Le [contrôle du cuivre](Cuivres.csv) compare les polygones normalisés de chaque couche et les pastilles. Les matrices identiques réutilisent H232 ou la première copie correspondante. Les différences ont déclenché 16 extractions pour les deux hypothèses de cuivre. Le [journal](ChargeCPU.csv) trace les reprises et les suspensions. Après le premier lot, le lien temporaire des dépendances a bloqué le nettoyage jetable. Le répertoire propre à ce lot a été vérifié et nettoyé. La reproduction utilise une copie des dépendances.

Pour chaque lettre, utiliser `python3 cpu.py boucles-A python3 boucles.py A` en remplaçant A par la lettre voulue. Puis `bash extraction.sh` et `python3 cpu.py comparaison python3 comparer.py`. Les tests des profils Druid sont traités à part dans H238.

Le [contrôle de pose H238](../238-druid/Assemblage.csv) confirme les 135 CMS. B et D font passer la distance minimale du repère C19 au vernis de 0,150666 à 0,143661 mm. Cette régression conforte le maintien de H227.
