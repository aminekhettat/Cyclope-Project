#ifndef CYCLOPE_H36_CADENCE_HPP
#define CYCLOPE_H36_CADENCE_HPP
#include <stdint.h>

namespace cyclope {
// Appeler depuis une tâche unique avec un temps monotone en microsecondes.
template<unsigned Ips> class Cadence {
    static_assert(Ips == 5 || Ips == 10, "Cadence hors etude");
    static constexpr int64_t periode = 1000000 / Ips;
    int64_t prochain = 0;
    int64_t dernier = 0;
    bool actif = false;
public:
    // Recontrôler l'autorisation après toute attente, avant de saisir la caméra.
    enum Etat { INTERDIT, ATTENDRE, CAPTURER, HORLOGE_INVALIDE };
    struct Decision { Etat etat; int64_t attente_us; };
    Decision verifier(int64_t maintenant, bool autorise) {
        if (!autorise) {
            actif = false;
            return {INTERDIT, 0};
        }
        if (maintenant < 0 || maintenant > INT64_MAX - periode ||
            (actif && maintenant < dernier)) {
            return {HORLOGE_INVALIDE, 0};
        }
        dernier = maintenant;
        if (actif && maintenant < prochain) {
            return {ATTENDRE, prochain - maintenant};
        }
        actif = true;
        // Aucun rattrapage en rafale si l'envoi précédent a débordé.
        prochain = maintenant + periode;
        return {CAPTURER, 0};
    }
};
}
#endif
