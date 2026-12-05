#!/bin/bash
# Reconstruye Gynecolopedia y deja dist listo para la rama main (solo tras el sí de Alex).
set -e
G=/home/user/work/gyn
cd $G
cp tools/remoto.json _img/lista.json
GX_REMOTO=1 python3 build.py > /tmp/build-gyn.log 2>&1 || { tail -5 /tmp/build-gyn.log; exit 1; }
tail -1 /tmp/build-gyn.log
for d in examenes en/exams congresos blog _img; do [ -e dist/$d ] || { echo "FALTA $d"; exit 1; }; done
