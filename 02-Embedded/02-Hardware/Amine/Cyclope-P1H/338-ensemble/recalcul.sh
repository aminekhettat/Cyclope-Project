set -eu
test "$(sha256sum ../333-angle/Correction/Cyclope.kicad_pcb | cut -d' ' -f1)" = 670fa682713199bfbe135e81fd806331648118345fcc93c8c890535fec83eff4
for p in nomenclature percages cuivre masse volumes verifier; do python3 cpu.py "$p" python3 "$p.py"; done
