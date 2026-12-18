#!/bin/bash
# Scaling on a budget: 3 widths (4 layers, head size 64) x 3 token budgets, each run with its own full schedule.
set -e
DATA=${DATA:-/data/videos/datasets/tinystories/tok4096}
for d in 256 384 512; do
  h=$((d / 64))
  for steps in 1000 2000 4000; do          # 4.1M, 8.2M, 16.4M tokens
    [ -f run_d${d}_s${steps}.json ] && python -c "import json,sys;d=json.load(open('run_d${d}_s${steps}.json'));sys.exit(0 if 'seconds' in d else 1)" && continue
    python ../tinyllm/train.py --train $DATA/train.bin --valid $DATA/valid.bin --dtype uint16 --vocab 4096 \
      --d $d --layers 4 --heads $h --ctx 256 --batch 16 --steps $steps --lr 6e-4 --warmup 100 --eval-every 250 \
      --out run_d${d}_s${steps}.json
  done
done
