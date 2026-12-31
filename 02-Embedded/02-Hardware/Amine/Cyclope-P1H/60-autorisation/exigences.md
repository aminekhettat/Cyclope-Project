# H60 · Autorisation caméra F2, F3, F7 et F18

Avant démarrage, maintenir GPIO38 bas par défaut. Interdire MCLK, forcer RESETB bas et PWDN haut dès que DOVDD est valide. Après stabilité réelle de DVDD, attendre au moins 5 ms, quitter PWDN puis maintenir RESETB bas au moins 1 ms. Attendre au moins 20 ms après libération de RESETB et 2 ms d’horloge avant SCCB. Inhiber les trois signaux avant perte du cœur et interdire un réarmement automatique. Comparer les ordres actifs, la haute impédance et les sorties figées. Contrôler aussi les courants de retour.
