# Vérifier la tension réellement reçue

Le [plan de référence](../04-camera/contacts.csv) du module 24 voies donne les paires suivantes. Les numéros P désignent des contacts de la nappe et ne sont pas des repères supplémentaires à imprimer.

| Voie | Point carte prévu | Mesure différentielle côté capteur | Intervalle H49 |
|---|---|---|---|
| DOVDD | TP14 | P11 moins P15 | 2,700 à 3,000 V |
| AVDD | TP15 | P4 moins P2 | 2,600 à 3,000 V |
| DVDD | TP16 | P10 moins P15 | 1,425 à 1,575 V |

Sur le PCB, prévoir TP17 à proximité de J2 sur la masse continue. Les mesures sur les pastilles de J2 ne voient pas la résistance de contact ou de la nappe. Pour la qualification, utiliser un échantillon de module instrumenté par le fabricant ou une charge d’essai reproduisant les impédances mesurées. Ne pas ajouter de carte au produit. Confirmer l’emplacement réel des condensateurs et la présence éventuelle d’une liaison interne entre P2 et P15. Ne pas court-circuiter les deux retours avec les masses des sondes. Employer des sondes différentielles synchronisées, caractériser leur charge et contrôler le décalage temporel.

Sur banc hors tension, mesurer les cinq chemins à quatre fils en isolant les chemins parallèles. Répéter aux limites de température, après cyclage du connecteur et sous vibrations. Vérifier la retenue et l’orientation du contact 1. Ne jamais provoquer une mauvaise masse avec la caméra active. Utiliser une charge factice pour injecter un défaut de contact. L’impédance dynamique se mesure séparément. La résistance DC ne borne pas le pic inductif.

## Fenêtre de charge établie

Employer le script uniquement après établissement des rails. Exporter une acquisition CSV synchrone avec séparateur point-virgule et point décimal. Toutes les tensions sont référencées à la même masse carte TP17 et les courants positifs vont vers la charge.

```
t_s;TP14;TP15;TP16;P11;P4;P10;P15;P2;I_IO_A;I_A_A;I_D_A
```

Lancer `python3 capture.py capture.csv 0.001` en remplaçant 0.001 V par l’incertitude absolue **par canal** réellement établie. La soustraction de deux canaux consomme deux fois cette incertitude au pire. Les échantillons classés invisibles correspondent à une anomalie ou une marge insuffisante au capteur pendant que le point carte reste dans sa plage. Ce calcul compare des points électriques. La résolution et la cadence de l’ADC embarqué restent à caractériser.

Le contrôle impose au moins 12 µs, au maximum 5 ns entre échantillons, un début à 2 mA ou moins par voie, une charge simultanée continue de 5 µs au moins à 12,8 / 35 / 80 mA ou plus et au moins 2,5 µs après retour à 2 mA ou moins. Vérifier séparément les temps de front, la bande passante et l’incertitude sur les courants. Le code de sortie non nul demande examen. Le code zéro porte uniquement sur la fenêtre et les rails observés. Les [tests du lecteur](essais.csv) sont synthétiques.

Aucun automatisme de réarmement sur retour de tension. En cas de défaut détecté, inhiber l’acquisition, invalider la scène, mémoriser le diagnostic et signaler l’événement. Le firmware seul ne peut pas découvrir une rupture invisible à ses entrées. Le contrôle de continuité est une opération de qualification et de production, pas une fonction déjà intégrée.
