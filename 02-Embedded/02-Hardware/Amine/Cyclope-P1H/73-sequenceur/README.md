# H73 · Regrouper la séquence caméra

**Décision de revue.** Conserver U301, U321 et U601 dans le bilan WROOM H72. L’intégration proposée ne garantit pas la surveillance de trois tensions au capteur et ajoute une étape de programmation OTP. Aucun changement de schéma.

## Comparaison à fonctions constantes

La [projection H68](../68-isolement-usb/reperes.csv) compte 120 pièces codées pour 50 références, deux options et 31 points de test à part. Remplacer uniquement la logique de séquence par un [SLG46620V Renesas](https://www.renesas.com/en/document/dst/slg46620-datasheet?language=en) sous V33, conserver C301 et retirer C321 et C601 conduirait, au mieux, à 116 pièces et 49 références. La réserve de 3 × 4 mm pour son STQFN 2 × 3, la réutilisation de U10 en marquage compact et les dimensions H69 donnent un gain de 45,79 mm². Ce scénario garde U161, Q601 et les protections indépendantes. Les mesures ADC amont et les points de test ne disparaissent pas. Aucun gain crédité à H72.

Le [relevé JLCPCB](catalogue.csv) indique 1,71 à 2,64 USD pour C5754303 seul contre 0,36 à 0,60 pour les trois boîtiers logiques et deux condensateurs économisés. Le modèle V des SLG46824 et SLG46826 reprogrammables est signalé indisponible au relevé. Le SLG46824 ne possède que deux comparateurs. Les versions G en TSSOP ne répondent pas au même objectif de place. Les SLG46537V et SLG47004V restent des références de prix, sans équivalence démontrée. Le courant de 0,37 µA du SLG46620 à 3,3 V concerne les cellules internes désactivées. Aucun gain de veille ou d’autonomie prouvé. La configuration unitaire, sa vérification au banc, les états pendant POR et la neutralisation des sorties en défaut seraient à garantir avant intégration.

## Élimination avant réalisation logique

Les registres 892 à 921 du SLG46620, révision 122, proposent notamment 50 à 1 200 mV par pas de 50 mV. Les tables 75 et 76 décrivent le gain direct ou divisé par 2, 3 ou 4. Le [balayage](seuils.csv) traite uniquement ces références fixes internes avec division idéale, sans hystérésis ni dispersion. Aucune valeur strictement entre 2,700 et 2,709994 V pour IO ou entre 1,425 et 1,453963 V pour le cœur. Le seuil 2,700 V exactement ne laisse aucune marge de propagation. Le résultat ne couvre pas les entrées externes, les diviseurs additionnels ou un calibrage. Le rejet de cette voie suffit pour ne pas générer d’image OTP. La logique numérique du candidat reste non démontrée.

## Écart entre J2 et le capteur

Les [128 transitoires LTspice](mesures.csv) conservent les courants de pointe H64. On ajoute les charges typiques de trois diviseurs sur la carte et compare deux sources imposées. Les modes 0 et 1 reprennent les masses séparées ou reliées par 10 mΩ. Les modes 2 et 3 dégradent un retour à 1 Ω. Le calcul du défaut manqué utilise un détecteur idéal placé avant la nappe, instantané et réglé exactement à la limite du capteur. Il indique une limite de l’emplacement de mesure.

| Source et modes | Cas | IO sous limite sans alerte | Cœur sous limite sans alerte |
|---|---:|---:|---:|
| H64, 0 et 1 | 32 | 11 | 6 |
| H64, 2 et 3 | 32 | 14 | 15 |
| 2,85 V, 0 et 1 | 32 | 0 | 6 |
| 2,85 V, 2 et 3 | 32 | 4 | 17 |

Les colonnes peuvent désigner le même cas. Le [bilan](bilan.csv) montre que l’écart dynamique IO peut atteindre 40,98 mV même sans panne de masse dans cette grille H64. Une mesure sur la carte ne suffit pas à garantir la tension locale. Conserver les mesures au capteur sur le banc et borner les pertes de la nappe avec les charges et capacités réelles.

Le scénario 2,85 V ±2 % avec 10 mΩ de source est une sensibilité. Le [TPS7A20285](https://www.ti.com/lit/ds/symlink/tps7a20.pdf) en DQN C3748388 est moins cher que le DBV C2866495 et le LP5907 C2877840 au relevé. TI spécifie ±1,5 % à partir de 3,15 V en entrée pour 1 à 300 mA. V33 peut tomber à 3,094 V dans les enveloppes d’étude. TI demande aussi de limiter le courant inverse à 5 % du courant nominal sur une courte durée. Ni la régulation aux coins bas ni le blocage inverse ne sont acquis. Ne pas substituer ces composants aux interrupteurs sur cette base.

## Reproduction

Exécuter depuis H73 `python3 -B modele.py`, puis LTspice 26.2.1 en mode batch sur nappeH73.cir. Lire le journal en UTF-8 avec `python3 -B controle.py`. Le catalogue est daté et peut être renouvelé dans une copie avec `python3 -B catalogue.py répertoire_de_cache`. Modèle de nappe et de charge uniquement. Aucun modèle constructeur de la matrice. SHA-256 du PDF Renesas c1440ba612e55b5a5d62e305bacdd8b46bf8101a78a8d7ac49882e656372311a et du PDF TI d742b23b3fbec4ada78e9c4fe80e94077c92ec8ef615b021e0507d266008486a.
