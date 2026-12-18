#!/bin/bash
# The big run: width 640, 4 layers, 10 heads (22.5M parameters; the size chosen in episode 8), ~24 hours on 8 threads.
# Safe to restart: --resume continues from the last checkpoint (written every 1,000 steps).
set -e
DATA=${DATA:-/data/videos/datasets/tinystories/tok4096}
python ../tinyllm/train.py --train $DATA/train.bin --valid $DATA/valid.bin --dtype uint16 --vocab 4096 \
  --d 640 --layers 4 --heads 10 --ctx 256 --batch 16 --steps 62000 --lr 6e-4 --warmup 1000 \
  --eval-every 1000 --tokenizer ../t04_tokenizer/tok_4096.json --sample-every 5000 \
  --ckpt checkpoint.pt --ckpt-every 1000 --resume --out run_big.json --save model_big.pt
