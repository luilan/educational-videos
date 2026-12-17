#!/bin/bash
# The first training run, with its sanity checks. Model: width 384, 6 layers (~12M parameters), tokenizer 4,096.
set -e
DATA=${DATA:-/data/videos/datasets/tinystories/tok4096}
TOK=../t04_tokenizer/tok_4096.json
COMMON="--train $DATA/train.bin --valid $DATA/valid.bin --dtype uint16 --vocab 4096 --d 384 --layers 6 --heads 6 --ctx 256 --batch 16"
# 1. overfit one batch: the loss on that batch should go to almost zero (the model and the loop can learn at all)
python ../tinyllm/train.py $COMMON --steps 300 --lr 1e-3 --warmup 20 --eval-every 100 --overfit-one-batch --out run_overfit.json
# 2. the real run: 40 minutes worth of steps, samples along the way
python ../tinyllm/train.py $COMMON --steps 3000 --lr 6e-4 --warmup 100 --eval-every 100 --tokenizer $TOK --sample-every 250 \
  --out run_first.json --save model_first.pt
