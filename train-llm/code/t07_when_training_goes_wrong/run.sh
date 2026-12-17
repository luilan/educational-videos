#!/bin/bash
# When training goes wrong, on purpose. Same model and data as episode 6, 600 steps each, gradient norms logged every step.
set -e
DATA=${DATA:-/data/videos/datasets/tinystories/tok4096}
C="--train $DATA/train.bin --valid $DATA/valid.bin --dtype uint16 --vocab 4096 --d 384 --layers 6 --heads 6 --ctx 256 --batch 16 --steps 600 --eval-every 50"
T=../tinyllm/train.py
python $T $C --lr 6e-4 --warmup 100 --out run_baseline.json                     # what episode 6 did
python $T $C --lr 6e-3 --warmup 100 --out run_lr10x.json                        # learning rate 10x too high
python $T $C --lr 3e-2 --warmup 100 --out run_lr50x.json                        # 50x too high
python $T $C --lr 3e-3 --warmup 0 --clip 0 --out run_nowarmup_noclip.json       # 5x, no warmup, no clipping
python $T $C --lr 6e-4 --warmup 100 --init-std 1.0 --out run_badinit.json       # weights 50x too large at the start
python $T $C --lr 6e-4 --warmup 100 --bug no-shift --out run_noshift.json       # targets not shifted by one
