#!/bin/bash
# Same model (1.4M-parameter-class, bytes), same budget (7,000 steps x 16 x 256 = 28.7M bytes), same seed, three datasets.
set -e
for name in raw clean dirty; do
  python ../tinyllm/train.py --train data/$name.bin --valid data/valid.bin --dtype uint8 --vocab 256 \
    --d 128 --layers 4 --heads 4 --ctx 256 --batch 16 --steps 7000 --lr 1e-3 --eval-every 500 \
    --out run_$name.json --save model_$name.pt
done
