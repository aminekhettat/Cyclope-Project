# H15 · Trois LDO commandables depuis le 3,3 V

**Choix pour la maquette de calcul.** Deux TLV75528PDBVR et un TLV75515PDBVR pour les voies DOVDD, AVDD et DVDD. Les deux sorties 2,8 V restent indépendantes. EN maintenus bas par 10 kΩ. Ce bloc remplace la production des tensions caméra dans les variantes sans ALDO. Il ne valide ni le verrou ni la protection inverse. Le routage produit reste suspendu.

[Schéma de travail](Camera.pdf) · [Nomenclature](nomenclature.csv) · [Relevé de prix](catalogue.csv) · [Simulation](bilan.txt) · [AMDEC](AMDEC.csv) · [Interface H16](../16-dvp/README.md)

## 1. Arbitrage sur la même fonction

|Configuration|Emprise rectangulaire du placement d’essai|Pièces et codes|USD indicatifs hors assemblage|Écart|
|---|---:|---|---:|---|
|TPS7A20 X2SON DQN|44,67 mm²|9 et 3|3,60 à 6,22|9 violations d’isolement sur les trois empreintes|
|TPS7A20 SOT-23-5 DBV|non placée|non chiffrée|non retenu|2,8 V C2869847 indisponible au relevé|
|TLV755P SOT-23-5 DBV|98,03 mm²|12 et 4|0,50 à 0,88|Trois rappels externes, encombrement supérieur|

Le premier montage exploite le rappel intelligent de 500 kΩ typique du TPS7A20. Ajouter les mêmes rappels externes au DQN pour renforcer son état OFF coûterait encore trois pièces. Les deux placements incluent six condensateurs, excluent le séquenceur, les protections additionnelles, la nappe et le tampon. Les prix proviennent des plages publiques par référence sans engagement de quantité. Le gain de coût du DBV s’accompagne de 53,36 mm² supplémentaires, soit 6,7 % du rectangle cible de 798 mm². Les taux de remplissage ne démontrent pas le passage dans le boîtier.

Le [cumul partiel](cumul.csv) H07 + H12 + H11 + H15 atteint 29 codes et 58 pièces, de 5,76 à 8,67 USD. Les résistances C25744 et capacités C52923 existent déjà ailleurs. Les deux références LDO sont nouvelles. Il manque notamment ESP, caméra et adaptation, jauge, USB, interface utilisateur, sondes et sécurités. Ne pas comparer ce sous-total aux 84 pièces de P1E comme une BOM complète.

## 2. Régulation et stabilité

Les [six contrôles TI](tiH15.csv) vérifient la réponse du modèle TPS7A20 à la commande et aux échelons 1 à 80 mA ou 1 à 35 mA. Les bancs à trois sorties appliquent ensuite les commandes à 0,1, 2,1 et 4,1 ms. Courants IO/A/D de 6/28/64 mA à 11 ms, puis +25 % à 13 ms. L’appel total simulé approche 122,5 mA. En régime établi à 3,3 V, ces trois régulateurs linéaires dissipent ensemble environ 132 mW aux courants nominaux et 165 mW pendant l’appel, hors pertes de repos. À inclure dans H06 avec les autres charges et le chemin vers la peau.

- [TPS7A20](tripleH15.csv), 36 cas. 1 ou 4,7 µF effectifs, 80 mΩ de chemin, réglages décalés de ±42 mV ou ±30 mV pour les voies 2,8 et 1,5 V. Avant défaut, minimum cœur 1,456 V. Ce décalage de consigne est une approximation des tolérances, distincte d’un modèle thermique.
- [TLV755P](tlvH15.csv), 24 cas. Même charge avec 80 ou 250 mΩ, consignes nominales. Minimum cœur 1,483 V avant défaut. Retrancher à titre de sensibilité 22,5 mV supplémentaires (1,5 %) laisse environ 35 mV sur 1,425 V. La fiche spécifie la précision dans des conditions particulières. La régulation à faible marge d’entrée et les effets thermiques restent à caractériser. Les deux minima ne classent pas les produits à tolérance égale.
- Pour chaque voie, CIN et COUT 1 µF nominal, 0402 X5R. Vérifier plus de 0,47 µF effectif pour le TLV755P après tension, tolérance, température et vieillissement. Le banc mutualise les 3 µF d’entrée et ajoute 100 nF hypothétiques sur chaque charge. La stabilité réelle dépend de la capacité du module, du routage et de l’ESR. Exiger une réponse amortie au connecteur et à la charge. L’étude transitoire ne fournit pas de marge de phase.

Les seuils d’analyse sont 2,70 V pour le tampon H16, 2,60 V pour AVDD et 1,425 V pour le cœur. Le premier franchissement n’autorise pas à lui seul la sortie de veille. Conserver les fenêtres stables et les délais de H14. Avec TLV755P, EN bas au plus 0,3 V et haut au moins 1 V. Tester la phase où le processeur est absent.

## 3. Coupure et réarmement

À 14 ms, essai 0 stable, essai 1 à 3,094 V d’après le creux H07, essai 2 à 2,95 V, essais 3 à 5 descendant à zéro en 200, 20 et 2 µs. Retour de la source à 16,01 ms. Le suivi prend comme référence un seuil fictif à 3,15 V puis la première perte parmi ESP sous 3 V et voies caméra. Les ordres de grandeur disponibles sont 9 µs, 0,9 µs et 0,11 µs. Le marqueur isolé force le pas fin sur les deux premières microsecondes. Aucune garantie de détection par ce seuil. Il serait également franchi dans le cas 1, ce qui menacerait la disponibilité sous radio.

**Défaut reproduit.** Dans les 18 effondrements TPS et 12 TLV, le cœur repasse au-dessus de 1,425 V après retour du bus si les commandes restent hautes. Le rail seul ne prouve pas une reprise d’image. Il suffit à refuser cette commande. La valeur simulée de DOVDD moins VIN atteint 1,65 V sur TLV. La fiche fixe VOUT au plus VIN + 0,3 V. Ces simulations au-delà de la limite signalent un risque, sans prédire les contraintes internes. Pour le TPS7A20, TI recommande au plus 5 % de 300 mA en inverse brièvement. L’essai utilise la tension au connecteur comme indicateur. Mesurer aussi la sortie locale et le courant inverse de chaque voie.

## 4. Réserve locale et coupure mémorisée

[24 contre-essais](secoursH15.csv). Cette expérience isole le problème électrique de perte du bus. Les trois LDO démarrent ensemble à vide pour établir le point initial, sans représenter une procédure de démarrage autorisée. L’appel est établi avant la chute de 2 µs. Une logique fictive indépendante supprime la charge active après 1, 5 ou 20 µs de délai à partir de 0,1 µs après le début du défaut. Elle abaisse ensuite EN_D à +2 µs, EN_A à +502 µs, EN_IO à +1002 µs et les conserve bas au retour du bus.

Le filtre de présélection impose que les trois minima restent dans la plage jusqu’à la réaction, que la différence de tension inverse reste sous 0,3 V et que les tensions résiduelles soient sous 100 mV avant l’étape suivante et au retour de la source. Ces critères ne valident pas la forme de l’horloge, l’absence d’injection ou le maintien des rails non coupés entre les étapes.

|Capacité effective totale en entrée|Liaison 60 mΩ bidirectionnelle|Blocage inverse idéal, 25 mV et 60 mΩ|
|---|---|---|
|1,5 et 3 µF|Échec pour tous les délais|Passe à 1 et 5 µs, échoue à 20 µs|
|10 et 22 µF|Échec pour tous les délais|Passe à 1, 5 et 20 µs|

À 10 µF et 20 µs, les minima sont de 1,482 V sur le cœur et 2,780 V sur DOVDD jusqu’à la réaction. Une capacité isolée peut toutefois maintenir la caméra active pendant que l’ESP s’éteint. La [perte d’alimentation du récepteur](../16-dvp/README.md) reste un risque majeur. Il faut tester le circuit de blocage réel avec son délai inverse, la charge de la logique de secours, les décharges, le déclenchement du verrou H12, l’inhibition matérielle des signaux et l’appel à la connexion. La protection et la capacité supplémentaire ne sont pas incluses dans le schéma ni le prix. Ne pas interpréter le succès du modèle idéal comme une autorisation d’ajout.

## 5. KiCad et fabrication

Le schéma est un bloc isolé de la future carte unique. Le port J0 virtuel matérialise les entrées et sorties externes. Le script de projection utilise le rectangle 42 × 19 mm sur quatre couches, sans créer de seconde carte ni de pistes. Les passifs sont en 0402 impérial.

- Pour le [DQN](dqn.rpt), l’empreinte KiCad Texas_X2SON-4_1x1mm_P0.65mm place le pad 5 à la masse. Le jeu réel de 0,1196 mm jusqu’aux autres réseaux enfreint la règle du projet de 0,20 mm et les [0,15 mm publiés par JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities/). Rejet sans dérogation. Ne pas supprimer le pad thermique pour passer le contrôle. [Essai](dqn.txt) et [BOM](dqn.csv).
- Pour le [DBV](drc.rpt), les broches sont IN 1, GND 2, EN 3, NC 4, OUT 5. [ERC](erc.rpt) sans message et 38 correspondances de broches contrôlées y compris le port. Aucune erreur géométrique ou de parité du bloc, **22 liaisons manquantes** puisque non routé. DRC global en échec attendu. [Implantation](implantation.txt). Aucun contrôle de collision 3D complet et aucune libération de fabrication.

## 6. Reproduction

1. Obtenir chez TI les fiches [TPS7A20](https://www.ti.com/lit/ds/symlink/tps7a20.pdf) et [TLV755P](https://www.ti.com/lit/ds/symlink/tlv755p.pdf), et les modèles [SBVM961](https://www.ti.com/lit/zip/sbvm961), [SBVM820](https://www.ti.com/lit/zip/sbvm820) et [SBVM828](https://www.ti.com/lit/zip/sbvm828) sous les noms ti.zip, 820.zip, 828.zip dans un même dossier.
2. Exécuter python3 modele.py chemin/ti.zip calcul avec dossier calcul existant. Les empreintes SHA-256 sont vérifiées. Le modèle TPS utilise VIN GND EN NC VOUT avec V_out localisé pour les trois voies. Les TLV utilisent EN GND VIN VOUT NC. Les noms génériques des sous-circuits TLV sont préfixés pour éviter les doublons. Aucun changement de loi électrique. Les modèles TI Final 1.00 omettent notamment température et courant de repos. Avertissement de diode numérique sur TPS. L’exploitation hors du domaine de fonctionnement ou au-delà des limites absolues sert à identifier un problème potentiel.
3. Exécuter variante.py puis secours.py avec Python 3, copier les quatre .cir vers calcul et lancer LTspice 26.2.1 en mode -b sur chacun. Rapatrier les .log en normalisant les chemins et fins de ligne. Lancer python3 -B controle.py calcul avec NumPy. Unités SI sauf indication contraire. Les colonnes de temps du script pour les franchissements et la marge sont en µs. Les deux valeurs de corner TLV désignent une impédance de trajet, celles du TPS une erreur de consigne.
4. Sous KiCad 9.0.8, utiliser sur une copie python3 schema.py --dqn puis python3 placement.py pour retrouver le rejet. Relancer sans --dqn pour régénérer le DBV, puis python3 cumul.py. Le projet de placement est temporaire, les rapports sont conservés. Le relevé JLCPCB peut être renouvelé par catalogue.py avec un dossier cache vide.
