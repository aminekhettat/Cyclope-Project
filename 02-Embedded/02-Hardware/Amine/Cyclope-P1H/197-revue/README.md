# Cyclope Gen3 · Revue de sécurité caméra H197

**Ne pas autoriser la mise sous tension du module.** Conserver [H164 Renfort](../164-diodes/Renfort/Cyclope.kicad_pro) comme référence, [H182 Couloir](../182-couloir/Couloir/Cyclope.kicad_pro) comme candidat cuivre et [H165 Mesure](../165-adc/README.md) comme proposition d’instrumentation. Les trois copies restent distinctes. Aucun nouveau composant retenu, aucune génération de carte à commander.

## Décisions par fonction

| Fonction | Résultat et preuve | Point ouvert |
|---|---|---|
| Distribution | [27 trajets à courants identiques](../187-bilan/Comparaison.csv). AL1 gagne 29,08 % de résistance face à H155. [318 vias contre 319](../187-bilan/Vias.csv). | La résistance de V33 vers le WROOM croît de 0,46 % par rapport à H164. Ne pas adopter H182 sans vérifier les autres marges. |
| Caméra IO | [H188](../188-contact/README.md) montre l’importance du contact J2.10. [LTspice H196](../196-fenetres/Minima.csv) recoupe les deux premiers minima H179 à moins de 1 µV. | Vérifier le retour numérique séparément et terminer le transitoire H179. Les résultats électriquement proches de la garde ne valident pas la série. |
| Marche | [H189](../189-dates/Temps.csv) respecte les 6 ms entre commandes sur les 1 000 configurations testées après correction. | Mesurer les instants électriques réels, la validité des trois rails et la perte d’alimentation avant firmware. |
| Arrêt | [H190](../190-cycle/Cycles.csv) reproduit trois défauts avec une voie encore commandée. [H192](../192-repli/Repli.csv) récupère 14 pertes d’écriture transitoires sur le banc. | Le diagnostic aval nécessite trois mesures. Conserver le défaut après une seconde commande réussie. Qualifier la persistance après reset et au retour USB. |
| Défaut permanent | [H191](../191-secours/Chemins.csv) vérifie 59 raccordements sur H182. Le WROOM et l’entrée du régulateur du cœur partagent V33. | EN_CORE et le reset ne couvrent pas un défaut interne traversant U153. |
| Surtension | [H193](../193-transfert/README.md) distingue la perte de régulation et la charge stockée. [H194](../194-reservoir/Module.csv) donne 18 dépassements sur 54 avec une charge équivalente à 80 mA et un départ à 1,5 V. Tous les 18 sont revenus sous 1,575 V à 250 µs. | Le seuil de fonctionnement de 1,575 V et la limite absolue de 3 V ne sont pas interchangeables. Obtenir du fournisseur l’enveloppe tension-durée et le détail des protections du module. |

## Décision nécessaire avant évolution matérielle

La protection par observation des trois rails, la limitation du pic et l’arrêt mémorisé ont des objectifs distincts. Un superviseur peut détecter une tension incorrecte sans interrompre le chemin d’énergie. Un retrait de V33 laisse la charge déjà accumulée dans C155. Un interrupteur placé après C156 doit aussi tenir compte de C18 et des capacités de nappe et de module.

L’[étude H195](../195-delai/README.md) donne 42,74 ns de délai minimal disponible avec une détection théorique sur C156 à 1,550 V pour rester dans la plage normale sur la grille sans charge. Ce chiffre n’est pas une spécification de choix de composant. Il dépend des hypothèses de défaut et des parasites omis. Aucune protection n’est validée sur ce calcul. Arbitrer le critère de protection et l’instrumentation avant modification du schéma.

## État du mandat de distribution

1. [Courants](../156-distribution/Courants.csv) et [sources](../156-distribution/Sources.csv) distinguent moyennes, valeurs efficaces et pointes. Les formes d’onde réelles de la batterie, du chargeur et du convertisseur restent à mesurer.
2. [Extraction multicouche](../156-distribution/README.md) et [comparaison H187](../187-bilan/README.md) conservent les conventions de charge et la distinction entre aller et retour. Les résistances de contacts ne sont pas garanties.
3. [Transitoires et thermique](../156-distribution/Synthese.md) restent à confronter à un prototype autorisé. Les limites de stabilité, température peau et cellule et CEM restent ouvertes.
4. [H182](../182-couloir/README.md) conserve 106 écarts de référence, zéro sur les profils expérimentaux, aucune connexion restante, aucune erreur de parité ou ERC. [Procédés](../156-distribution/Procede.md) à confirmer avant série.
5. Les 166 implantations et le contour sont conservés. Le cas haut de 55,561 g dépasse encore la limite de 50 g. Aucun élargissement de coque ni changement d’architecture.
6. La suppression supplémentaire essayée en [H178](../178-al1/README.md) dégrade les résultats. Le nombre retenu pour les essais reste 318.
7. Le [registre consolidé](Registre.csv) rassemble 183 observations historiques ouvertes dont 95 en F3. Ce nombre inclut les variantes. Aucune clôture de risque sur la seule base d’une simulation.

## Reproduction et suite

Sous jetable.py à priorité basse, utiliser `python3 cpu.py registre python3 registre.py` puis `python3 cpu.py audit python3 audit.py`. Le [contrôle](audit.py) vérifie des résultats ciblés, les liens locaux de H188 à H196 et la conservation des originaux H154, H155 et H156 Angle depuis b6ee286. Le [registre](registre.py) vérifie les admissions et reprises enregistrées de H157 à H196. Répéter ce contrôle après clôture des journaux actifs. [CPU H197](ChargeCPU.csv).

À la rédaction, le calcul Front179 est en cours au-delà des deux fenêtres examinées. Masse H175 a écrit les points exploités mais son journal LTspice ne se finalise pas. Conserver les preuves et ne pas assimiler cette exécution à une fin normale. Pas de relance en double.
