# H108 · Déconnecter les GPIO avant la conduction vers V33

F3 F4 F7 F9 F18. Tester une comparaison matérielle des deux rails indépendante du délai de CHIP_PU. Conserver H60, la séquence locale du cœur, les quatre tirages de 1,5 kΩ à DOVDD et le drain ouvert. Éviter la mise à la masse des GPIO au repos. Vérifier la décharge rapide, les dispersions de seuil et de délai, la charge de bus, le démarrage sans ARM, la réapparition de V33 et la perte simultanée de SYS. Pas de routage produit sur résultat indirect ou incomplet.
