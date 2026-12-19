#!/bin/bash
# Episodes 13-14 on the attempt-2 SFT model of episode 12.
set -e
cd t13_preference_tuning
rm -f pairs.jsonl run_pairs.txt
python ../tinyllm/dpo.py pairs --sft ../t12_instruction_tuning/sft.pt --data ../t12_instruction_tuning/data/prefs.jsonl --out pairs.jsonl --prompts 1000 --k 8 --threads 12 > run_pairs.txt 2>&1
python ../tinyllm/dpo.py train --sft ../t12_instruction_tuning/sft.pt --pairs pairs.jsonl --out dpo.pt --beta 0.1 --lr 5e-6 --epochs 1 --threads 12 > run_dpo.txt 2>&1
python ../t12_instruction_tuning/evaluate.py dpo.pt eval_dpo.json
cd ../t14_shipping && python ship.py ../t12_instruction_tuning/sft.pt ship.json
