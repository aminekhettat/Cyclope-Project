# Cyclope Gen3 · Décision H156 Angle

**Retenir la [copie Angle](Angle/Cyclope.kicad_pro) pour poursuivre les études. Fabrication, mise sous tension et port humain restent bloqués.** Les chemins relatifs partent de 156-distribution. H154, H155 et le [premier état H156](KiCad/Cyclope.kicad_pro) sont conservés. [Dossier de calcul et reproduction](README.md) et [contrôle des résultats](audit.py).

## Ce qui change

| Critère | H155 | H156 Angle | Preuve |
|---|---:|---:|---|
| Boucle cuivre batterie à 20 °C | 79,160 mΩ | 74,565 mΩ | [Extraction](Convergence.csv) |
| Perte BAT aller à 70 °C sur le cycle étudié | 3,26 mW | 3,03 mW | [27 trajets](Bilan.csv) |
| Minimum SYS au retrait USB en émission | 2,983 V | 2,988 V | [Transfert conditionnel](Transfert.csv) |
| Minimum WROOM en capture et émission | 3,2607 V | 3,2610 V | [LTspice TPS63802](Conversion.csv) |
| Minimum WROOM sous 858 mA agrégés | 3,1493 V | 3,1491 V | [Journal](Conversion.txt) |
| Vias totaux, GND et V33 | 319, 68, 28 | 319, 68, 28 | [Par réseau](Vias.csv) |
| Écarts DRC initial, expérimental, 4 mil | 108, 0, 12 | 107, 0, 0 | [Rapports et limites](README.md) |
| ERC, connexions restantes, divergences | 0, 0, 0 | 0, 0, 0 | [ERC](Angle-erc.json), [DRC et parité](Angle-reference.json) |

Le bénéfice principal vient des [19 élargissements BAT](Elargissements.csv). Le gain de 5,8 % sur la boucle ne résout pas la sous-tension caméra. Le changement de quelques dixièmes de millivolt au WROOM est trop faible pour conclure à une différence physique. Les [12 segments repris](Angle.csv) améliorent le minimum du couloir à 0,102 mm. Aucun des [52 passages](Passages.csv) étudiés ne permet de retirer une paire de vias aux jeux de 0,15 mm et 0,30 mm du bord. Gain retenu de 0 %, sans preuve d’optimalité globale.

Aucun changement de [nomenclature héritée](../154-chgled/BOM.csv), 166 implantations, quatre couches, PCB de 1 mm. AXP2101, TPS63802, WROOM-1-N16R8 et les trois TXU0104 sont conservés. Le projet reste soumis aux [hypothèses de procédé](Procede.md).

## Ce qui bloque et comment reprendre

1. **Avant tout essai électrique**, obtenir le profil usine U1 et les limites du pack. Établir sur support autorisé la séquence réelle avant firmware, la sonde, la charge et la reprise, les droits USB et l’absence de réveil fonctionnel intempestif. Les [essais USB](Transition.csv) ne modélisent pas les garanties de la protection. Les pics sans TVS et sans limitation ne doivent pas être utilisés comme mesures réelles.
2. **Caméra.** À 1 nF, écarter le calendrier fixe 1/4/6 ms. Valider chaque rail aval avant le suivant. L’option 330 pF améliore le délai et laisse encore IO à 2,689 V dans le cas défavorable des [essais](Camera.csv). Confirmer sur fiche et par mesure la tension requise au capteur et aux circuits logiques. Si la charge impose 100 mA avec ALDO à 2,716 V, il faut moins de 160 mΩ au total pour viser 2,70 V. La piste AL1 seule atteint 161 mΩ. Comparer alors un autre trajet et une alimentation régulée dédiée avant arbitrage. Aucune substitution engagée.
3. **Distribution.** Relever simultanément J3, U1.33, U1.34, U1.17, U3.10, U4.2 et les rails J2, chacun avec retour local. Comparer les deux cartes à courant identique, en quatre fils pour les résistances, en séparant pack, contacts et cuivre. Capturer courant L1 et tension de chaque nœud de commutation avec boucle de sonde courte. Contrôler démarrage, retrait, charge, défaut, récupération et stabilité à plusieurs charges et températures. Les essais temporels ne prouvent pas la marge de phase. Relever les profils moyens, efficaces et de pointe sur au moins un cycle complet synchronisé avec le firmware.
4. **Routage et procédé.** Commencer par les deux vias BOOT et RUN, puis les passages VRTC et CHGLED au bord. Il reste [32 écarts](Angle-110.json) au jeu visé et le [déplacement au bord](Bord.json) crée 24 conflits. Faire confirmer le procédé exact avant tout choix de classe. Après modification, recalculer la distribution, contrôler les [retours](References.csv), l’impédance USB, la synchronisation DVP et la radio avec l’antenne montée.
5. **Boîtier.** La [masse haute](Masse.csv) dépasse la cible de 5,555 g. Le modèle X5.5 dépasse aussi le volume autorisé. À 35 °C, le [modèle fermé](Boitier.csv) atteint 41,03 °C localement en capture et 47,10 °C en charge active, contre un critère exploratoire de 37,35 °C. Tester sur mannequin les deux sens de port avec thermocouples, limitation indépendante et sonde cellule. Ne pas extrapoler une autonomie garantie à partir des seuls [courants](Sources.csv). L’enveloppe et la répartition des masses exigent un arbitrage avant modification.

Les [81 risques AMDEC](AMDEC.csv) restent ouverts. Les résultats sont calculés ou simulés. Aucune mesure sur prototype n’a été effectuée. Les simulations n’ont pas été répétées pour les réseaux dont le cuivre et les entrées des modèles restent identiques. Les [mesures CPU](ChargeCPU.csv) couvrent les calculs depuis le changement de règle.
