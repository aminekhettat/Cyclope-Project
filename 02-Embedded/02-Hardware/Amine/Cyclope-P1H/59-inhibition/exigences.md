# H59 · Critères avant essais F3, F7, F18

Vérifier sur défaut en capture que RESETB est bas et que XVCLK ne peut plus monter avant la sortie de plage de DVDD. Exiger aussi PWDN haut en repli. Essayer relâchement des GPIO, pilote bas persistant et perte simultanée de la commande de cœur. Comparer aux délais H57. Vérifier séparément la montée initiale, les rails partiellement alimentés et le réarmement. Conserver les drains ouverts et les rappels de 2,2 kΩ à DOVDD. Ne pas traiter les seuils à 1,8 V comme des garanties à 2,8 V.
