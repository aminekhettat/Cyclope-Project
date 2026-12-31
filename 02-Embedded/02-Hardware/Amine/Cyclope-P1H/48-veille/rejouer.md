# Rejouer H48

Utiliser des copies dans un répertoire temporaire, hors des originaux. LTspice 26.2.1 sous Wine, KiCad 9 avec pcbnew et Python 3.

1. Obtenir [SLVMCE9](https://www.ti.com/lit/zip/SLVMCE9) puis appliquer [modele.py de H14](../14-camera/modele.py) au ZIP, sortie h48sw.lib. SHA-256 attendu 28e1f37410545013c0c55a2cbeebf688b1e776a76c5b67d316beaf8abe27e260. TI précise que les effets de température ne sont pas modélisés.
2. Préparer TLV75515P_TRANS.lib avec [les archives et le script H15](../15-ldo/README.md), dont [SBVM820](https://www.ti.com/lit/zip/sbvm820). SHA-256 adapté da29f863afa4b2319a1597f9700053a7df002e03bdbac7741534891d4acb0197. Ne pas inverser les broches du modèle et du boîtier physique.
3. Exécuter en batch LTspice les bancs veille, rails, retour, plateau, coupure, ldo, amont, sequence et rampe, tous suffixés H48.cir. Rapatrier les journaux après suppression des chemins locaux. Le coefficient de diode très faible signalé par LTspice est conservé dans les journaux. Le dixième fichier tiH48.cir est un essai exploratoire non comptabilisé. Il a été arrêté avec accord du propriétaire après des pas infimes au voisinage de 5,003 ms sur le premier cas. Aucune valeur de coupure ne lui est attribuée. Les essais séparés et la séquence hybride ont abouti indépendamment.
4. Lancer python3 controle.py pour contrôler les mesures et régénérer les CSV, python3 enveloppe.py pour les calculs statiques supplémentaires, python3 kicad.py puis python3 budget.py pour les projections et le décompte. Les valeurs de température des journaux comportent le signe degré. Les relevés JLC ne sont pas requis pour rejouer la comparaison, les instantanés sont archivés.
5. Pour qualifier le lot, mesurer courant batterie hors USB, branches V33 et SYS et retours au connecteur caméra. Observer les fronts sur les deux côtés des interrupteurs. Tester les brèves pertes d’alimentation, le profil usine, la radio active, la charge USB-C, la sonde de cellule et la température du capteur dans le boîtier fermé. Mesurer l’ESD selon le plan IEC, en distinguant immunité du produit et protection des circuits.

## Traces interrompues

Les deux calculs redondants chemin5H36.cir et tiH48.cir ont été arrêtés sur autorisation explicite. Les fichiers .cir, .raw et .log ont été figés avant arrêt et vérifiés par SHA-256. Ils sont conservés dans le dossier local Cyclope-traces-partielles-H36-H48 voisin du dépôt. Les empreintes sont également dans [traces.sha256](traces.sha256). Ces traces incomplètes sont exclues des décomptes de validation. H36 conserve les résultats convergés sous Gear.
