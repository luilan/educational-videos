#!/bin/bash
# Episodes 10-14 on the big model of episode 9 (run from train-llm/code).
set -e
B=../t09_big_run/model_big.pt
cd t10_measuring && python measure.py $B measure.json && cd ..
cd t11_what_it_learned && python learned.py $B learned.json && cd ..
cd t12_instruction_tuning
python ../tinyllm/finetune.py --base $B --data data/train.jsonl --out sft.pt --steps 1250 --threads 12 > run_sft.txt 2>&1
python evaluate.py $B eval_base.json
python evaluate.py sft.pt eval_sft.json
cd ../t13_preference_tuning
python ../tinyllm/dpo.py pairs --sft ../t12_instruction_tuning/sft.pt --data ../t12_instruction_tuning/data/train.jsonl --out pairs.jsonl --prompts 600 --k 8 --threads 12 > run_pairs.txt 2>&1
python ../tinyllm/dpo.py train --sft ../t12_instruction_tuning/sft.pt --pairs pairs.jsonl --out dpo.pt --beta 0.1 --lr 5e-6 --epochs 1 --threads 12 > run_dpo.txt 2>&1
python ../t12_instruction_tuning/evaluate.py dpo.pt eval_dpo.json
cd ../t14_shipping && python ship.py ../t12_instruction_tuning/sft.pt ship.json
