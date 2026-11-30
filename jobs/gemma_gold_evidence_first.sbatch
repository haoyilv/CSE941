#!/bin/bash -login
#SBATCH -A wang-compbio
#SBATCH -p general-long-gpu
#SBATCH --time=24:00:00
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=8
#SBATCH --mem=128G
#SBATCH --gpus=a100:1
#SBATCH --job-name=housing_gold_first
#SBATCH --output=results/logs/gold-first-%j.out
set -euo pipefail
cd "${SLURM_SUBMIT_DIR:?Submit from the project root}"
unset PYTHONPATH
export HF_HUB_OFFLINE=1
export TOKENIZERS_PARALLELISM=false
OUT=results/directqa_gold_evidence_first.jsonl
PY=../gemma_venv/bin/python
"$PY" scripts/run_reasoning_eval.py --questions-zip ../questions.json.zip \
  --split results/step4_split.json --model-path ../models/gemma-4-26B-A4B-it \
  --evidence-mode gold --prompt-style evidence_first --max-input-tokens 8192 \
  --max-new-tokens 384 --output "$OUT"
python3 scripts/score_predictions.py "$OUT" --split results/step4_split.json \
  --output results/directqa_gold_evidence_first_summary.json
python3 scripts/compare_gold_reasoning.py
