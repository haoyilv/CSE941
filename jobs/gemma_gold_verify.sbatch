#!/bin/bash -login
#SBATCH -A wang-compbio
#SBATCH -p general-long-gpu
#SBATCH --time=12:00:00
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=8
#SBATCH --mem=128G
#SBATCH --gpus=a100:1
#SBATCH --job-name=housing_gold_verify
#SBATCH --output=results/logs/gold-verify-%j.out
set -euo pipefail
cd "${SLURM_SUBMIT_DIR:?Submit from project root}"
unset PYTHONPATH
export HF_HUB_OFFLINE=1
export TOKENIZERS_PARALLELISM=false
OUT=results/directqa_gold_verify.jsonl
../gemma_venv/bin/python scripts/run_reasoning_eval.py \
    --questions-zip ../questions.json.zip --split results/step4_split.json \
    --model-path ../models/gemma-4-26B-A4B-it --evidence-mode gold --prompt-style verify \
    --draft-predictions results/directqa_gold_direct.jsonl \
    --max-input-tokens 8192 --max-new-tokens 384 --output "$OUT"
python3 scripts/score_predictions.py "$OUT" --split results/step4_split.json \
    --output results/directqa_gold_verify_summary.json
