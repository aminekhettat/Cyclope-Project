# H178 · Peut-on retirer les deux vias proches de U151 ?

**Variante rejetée.** Les [64 essais géométriques](Passages.csv) interrogent quatre passages à huit largeurs et deux jeux. La fenêtre exploratoire de 0,302 mm au bord permet une liaison au recto. La [règle KiCad](../155-serigraphie/essai/Cyclope.kicad_dru) impose 0,50 mm pour AL1. Les exceptions locales de VRTC et CHGLED ne s’appliquent pas à cette alimentation. Aucun profil n’a été assoupli.

## Essais sur copie de H164

- La [première tentative](DeuxVias.json) déconnecte TP22 au dos, en retirant les deux vias à (79,70 / 64,80) et (82,60 / 65,05) mm. Le point de test nécessite le premier.
- La [seconde copie](Traverse) garde le branchement de TP22 et retire uniquement le second via. L’alimentation passe près de C152 au recto. Le [contrôle](comparer.py) retrouve les 166 implantations et 317 vias contre 318, soit 0,31 % de moins. AL1 en conserve cinq sur six. [Surfaces](Surfaces.csv) après remplissage. Les plans GND et V33 changent autour du via retiré.
- La [référence](reference.json) donne 109 écarts contre 106. Les [trois écarts](030.json) ajoutés subsistent sur les quatre profils expérimentaux. Le retrait réel de 0,31 mm manque de 0,19 mm. ERC, connexions restantes et parité sont à zéro pour la seconde copie.
- Les [extractions à 40 µm](AL1-0.04.csv) et [20 µm](AL1-0.02.csv) donnent 129,652 et 129,751 mΩ à 20 °C. La [base](../161-bord/AL1-0.02.csv) est à 128,612 mΩ au pas fin. L’économie de 3,054 mΩ dans les trous et de 2,617 mΩ au dos est annulée par 6,810 mΩ supplémentaires sur le recto. La hausse de 1,139 mΩ et les trois écarts suffisent à rejeter la variante avant simulation de charge.

## Reproduction

Dans ce répertoire sous jetable.py à priorité basse, utiliser `python3 cpu.py passage python3 passages.py` puis `bash suite.sh` pour la copie à un via supprimé. Le premier rapport à deux vias est une trace de mise au point. Le journal conserve les essais de génération échoués. La génération finale opère sur le texte d’une copie puis recharge et remplit les plans sous KiCad. [AMDEC](AMDEC.csv) et [journal CPU](ChargeCPU.csv).
