# H46 · Indication de charge sans démarrer l’ESP32

**Option privilégiée à tester sur lot.** Si le fabricant garantit VRTC à 3,0 V et le rappel CHGLED sur ce même rail, relier l’anode rouge à VRTC. Si le rappel est indépendant, essayer 2,5 V en premier et vérifier la visibilité. Ne pas programmer un nouveau profil après chaque démarrage pour obtenir cette fonction. Sans garantie de configuration ni essai optique, garder le témoin [H38](../38-axp/README.md) et la LED simple dans le chiffrage Ac.

## Répartition des commandes

[Schéma](Signal.pdf). La broche 28 de U1 alimente déjà C27 de 1 µF dans la référence. Le rouge indépendant de D9 rejoint CHGLED par R381 de 2,2 kΩ. La [fiche AXP2101](https://datasheet.lcsc.com/datasheet/pdf/4f32bb3c83a61e426b4e09c536b24324.pdf) donne 30 mA pour RTCLDO, précision ±10 %, et mentionne un rappel à un LDO sans préciser lequel. Vérifier la tension au repos, la source de secours, les charges existantes et la stabilité avec le découplage réel. Les 30 mA ne sont pas un budget libre. Aucun lien logique avec EN ni demande de réveil par logiciel.

|État|Commande proposée|Limite|
|---|---|---|
|Charge seule|Rouge fixe, AXP type A|Extinction ambiguë entre charge terminée et conditions absentes|
|Défaut de charge|Rouge 1 Hz à 25 % pour alarme interne ou 4 Hz pour surtension|Type A requis dès le premier branchement, REG69 dépend des options usine|
|Marche|Vert 50 ms toutes les 5 s via GPIO40 haut|Désactiver les rappels pendant le repos|
|Action, batterie faible, défaut système|Une, deux ou trois impulsions bleues via GPIO40 bas|Priorité au défaut, annonce non visuelle à maintenir|

Le rouge peut se superposer aux autres émissions. La jauge et le diagnostic précis passent par le retour non visuel en fonctionnement. Aucun diagnostic vocal de charge seule n’est attribué à l’ESP32 éteint.

## 540 simulations LTspice

[Netlist](anodeH46.cir) · [Données](anode.csv) · [Synthèse](bilan.csv). Les 15 niveaux couvrent quatre réglages VRTC à −10 %, nominal et +10 %, puis trois niveaux SYS. Rappel de 10 kΩ, 100 kΩ ou 1 MΩ vers 1,8, 3 ou 3,3 V ou vers la tension d’anode. Trois diodes ajustées de 1,8 à 2,4 V à 20 mA selon [H38](../38-axp/README.md). Sortie basse de 30 Ω, résistance série nominale. Les 27 cas de rappel identique à SYS sont un contrôle numérique, exclus des comparaisons physiques. Pas de modèle optique, de macro-modèle AXP ni de caractérisation aux faibles courants.

|Anode et rappel indépendant|Charge en µA|Résiduel maximal en µA|
|---|---:|---:|
|SYS|467 à 1 448|127,93|
|VRTC 1,8 V|0,032 à 229|< 0,001|
|VRTC 2,5 V|96,64 à 553|0,0101|
|VRTC 3,0 V|274 à 791|14,31|
|VRTC 3,3 V|387 à 934|37,29|

Avec une source réellement commune, le modèle à 3 V donne 275 à 791 µA en charge et un résiduel inférieur à 1 nA. L’égalité imposée des tensions explique ce résultat. À 1,8 V le courant minimal est insuffisant pour retenir le montage. À 2,5 V contrôler aussi la polarisation inverse simulée jusqu’à 1,05 V. Le cas VRTC absent avec CHGLED polarisé exige une mesure distincte. Un retour de courant dans un LDO incapable d’absorber le courant pourrait modifier la tension calculée.

## Coût et contrôles

Même [nomenclature](nomenclature.csv) que H38, [prix JLCPCB](../38-axp/catalogue.csv) inchangés. Le bloc optionnel vaut 0,0269 à 0,0538 USD. La projection Ac avec RGB reste à **120 poses et 50 codes**. Les deux autres canaux conservent le 3,3 V commuté. Mesurer l’extinction, l’intensité derrière la fenêtre de façade et le courant de veille en température avant de retenir la LED.

Exécuter le .cir en mode batch LTspice, puis python3 controle.py, python3 schema.py et python3 placement.py sous KiCad 9. Dix-sept broches vérifiées. ERC sans message, DRC géométrique à 0,15 et 0,20 mm et parité sans erreur. Quatre liaisons ouvertes attendues sur la projection temporaire quatre couches, code 5. Aucun routage produit ni essai de façade réalisé.
