set -eu
while systemctl --user is-active --quiet cyclope-v05-ti.service; do sleep 15; done
python3 controle_ti.py > calculs/controle-ti.txt 2>&1
