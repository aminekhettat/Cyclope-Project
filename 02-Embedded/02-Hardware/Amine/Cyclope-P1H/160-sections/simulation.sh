set -eu
for m in marges generer;do python3 cpu.py "160-$m" python3 "$m.py";done
python3 lancer.py
python3 cpu.py 160-verifier python3 verifier.py
python3 cpu.py 160-domaine python3 -c "import modele,runpy;runpy.run_path('../159-passage/domaine.py')"
