# H107 · Isoler les quatre commandes en perte de V33

F3, F4, F7, F9, F18. Conserver les GPIO14, 21, 12 et 13 en drain ouvert, quatre rappels de 1,5 kΩ sur DOVDD commuté et aucun rappel au 3,3 V. Tester l’effet d’un commutateur sur le niveau bas, la réception du haut, l’acquittement et le retour de courant en panne. Évaluer la commande par CHIP_PU, la protection de RESETB hors alimentation et le coût complet. La remise sous tension ne doit pas produire une reprise non autorisée.
