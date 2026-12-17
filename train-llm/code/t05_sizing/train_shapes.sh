#!/bin/bash
# Each shape gets the same 30 minutes: twice the 15-minute step count measured by sizing.py. lr 6e-4 for all.
set -e
DATA=${DATA:-/data/videos/datasets/tinystories/tok4096}
for shape in wide-shallow balanced narrow-deep; do
  read d L h S < <(python -c "import json;r=json.load(open('sizing.json'))['$shape'];c=r['config'];print(c['d'],c['layers'],c['heads'],2*r['steps_15min'])")
  python ../tinyllm/train.py --train $DATA/train.bin --valid $DATA/valid.bin --dtype uint16 --vocab 4096 \
    --d $d --layers $L --heads $h --ctx 256 --batch 16 --steps $S --lr 6e-4 --eval-every 200 --out run_$shape.json
done
