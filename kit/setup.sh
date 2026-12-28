#!/bin/bash
# Richtet die Werkstatt in ~/v ein (Stimme, Schriften, Pakete)
set -e
D=$(cd "$(dirname "$0")" && pwd); mkdir -p ~/v ~/.fonts; cd ~/v; cp "$D"/*.py .
pip install -q piper-tts cairocffi fonttools brotli opencv-python-headless 2>/dev/null || true
npm i --silent @fontsource/grenze @fontsource/grenze-gotisch
python3 - <<'P'
from fontTools.ttLib import TTFont
import os
for p,o in(('grenze/files/grenze-latin-700-normal.woff2','Grenze-Bold'),('grenze-gotisch/files/grenze-gotisch-latin-700-normal.woff2','GrenzeGotisch-Bold')):
    f=TTFont('node_modules/@fontsource/'+p);f.flavor=None;f.save(os.path.expanduser(f'~/.fonts/{o}.ttf'))
P
fc-cache -f
if [ ! -d voice ]; then curl -sSL -o v.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-de_DE-thorsten-high.tar.bz2; mkdir voice; tar xjf v.tar.bz2 -C voice --strip-components=1; fi
