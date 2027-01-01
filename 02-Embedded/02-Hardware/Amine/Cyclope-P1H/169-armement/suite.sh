set -eu
python3 cpu.py generation python3 generer.py
python3 lancer.py
python3 cpu.py lecture python3 lecture.py
python3 cpu.py compiler g++ -Wall -Wextra -Werror -pedantic -fsanitize=undefined -fno-sanitize-recover=all -std=c++17 -O2 controle.cpp -o "$BS_SESSION_TMP/controle"
python3 cpu.py controle "$BS_SESSION_TMP/controle" <Instants.txt >"$BS_SESSION_TMP/Phases.csv"
cp "$BS_SESSION_TMP/Phases.csv" .
python3 cpu.py sensibilite python3 sensibilite.py
