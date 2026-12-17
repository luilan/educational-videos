#!/bin/bash
# Heavy duplication (seed 0) and a second seed for raw, clean and dirty: is a 0.005 difference noise?
set -e
run() {  # name seed
  python ../tinyllm/train.py --train data/$1.bin --valid data/valid.bin --dtype uint8 --vocab 256 \
    --d 128 --layers 4 --heads 4 --ctx 256 --batch 16 --steps 7000 --lr 1e-3 --eval-every 500 --seed $2 \
    --out run_$1_s$2.json --save model_$1_s$2.pt
}
run dirty_heavy 0
for name in raw clean dirty; do run $name 1; done
