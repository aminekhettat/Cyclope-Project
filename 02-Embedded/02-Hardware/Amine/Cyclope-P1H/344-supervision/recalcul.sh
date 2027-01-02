set -eu
test "$(sha256sum ../333-angle/Correction/Cyclope.kicad_pcb | cut -d' ' -f1)" = 670fa682713199bfbe135e81fd806331648118345fcc93c8c890535fec83eff4
python3 cpu.py demarrage python3 demarrage.py
python3 cpu.py contacts python3 extraire.py
python3 cpu.py perturbations python3 couplage.py
export PCB="$BS_SESSION_TMP/supervision"
cp -r ../333-angle/Correction "$PCB"
for p in J; do
 for item in V33:0.11 GND:0.14 V33:0.16 GND:0.20; do
  net=${item%:*}
  h=${item#*:}
  if [ ! -s "$p-$net-$h-Z.csv" ];then python3 cpu.py "$p-$item" python3 ports.py "$p" "$net" "$h"; fi
 done
done
python3 cpu.py plages python3 boucle.py J
