#!/bin/bash
# Second instruction-tuning attempt (episode 12): 3x the learning rate, 3 epochs; then episodes 13-14 on it.
set -e
B=../t09_big_run/model_big.pt
cd t12_instruction_tuning
mv run_sft.txt run_sft1.txt 2>/dev/null || true; mv sft.pt sft1.pt 2>/dev/null || true; mv eval_sft.json eval_sft1.json 2>/dev/null || true
python ../tinyllm/finetune.py --base $B --data data/train.jsonl --out sft.pt --steps 3750 --lr 3e-4 --threads 12 > run_sft2.txt 2>&1
python evaluate.py sft.pt eval_sft2.json
cd ../t13_preference_tuning
rm -f pairs.jsonl run_pairs.txt
python ../tinyllm/dpo.py pairs --sft ../t12_instruction_tuning/sft.pt --data ../t12_instruction_tuning/data/train.jsonl --out pairs.jsonl --prompts 600 --k 8 --threads 12 > run_pairs.txt 2>&1
python ../tinyllm/dpo.py train --sft ../t12_instruction_tuning/sft.pt --pairs pairs.jsonl --out dpo.pt --beta 0.1 --lr 5e-6 --epochs 1 --threads 12 > run_dpo.txt 2>&1
python ../t12_instruction_tuning/evaluate.py dpo.pt eval_dpo.json
cd ../t14_shipping && python ship.py ../t12_instruction_tuning/sft.pt ship.json
