#!/bin/bash
# Same model body (width 128, 4 layers), same steps and tokens per step, one run per tokenizer.
set -e
for V in 1024 4096 8192 16384; do
  python ../tinyllm/train.py --train data/${V}_train.bin --valid data/${V}_valid.bin --dtype uint16 --vocab $V \
    --d 128 --layers 4 --heads 4 --ctx 256 --batch 16 --steps 7000 --lr 1e-3 --eval-every 500 \
    --out run_$V.json --save model_$V.pt
done
