set -eu
f="${1:-$HOME/Documents/Codex-Tour}/Cyclope-RFQ/Integration.blend"
digest=$(sha256sum "$f"|cut -d' ' -f1)
test "$digest" = d11c1f6d4b5877e82b37897fbfe810a15c3039da8f30c990d221764734c02edb
blender -b --factory-startup --disable-autoexec "$f" --python-exit-code 1 -P cao.py
test "$digest" = "$(sha256sum "$f"|cut -d' ' -f1)"
