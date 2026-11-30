#!/bin/bash -login
#SBATCH -A wang-compbio
#SBATCH -p general-long-gpu
#SBATCH --time=24:00:00
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=8
#SBATCH --mem=128G
#SBATCH --gpus=a100:1
#SBATCH --array=0-2%2
#SBATCH --job-name=housing_qwen_gold
#SBATCH --output=results/logs/qwen-gold-%A_%a.out
set -euo pipefail
cd "${SLURM_SUBMIT_DIR:?Submit from the project root}"
unset PYTHONPATH
export HF_HUB_OFFLINE=1
export TOKENIZERS_PARALLELISM=false
PY=../gemma_venv/bin/python
MODEL=../models/Qwen3-30B-A3B-Instruct-2507
test -s "$MODEL/download_provenance.json"
case "$SLURM_ARRAY_TASK_ID" in
    0) STYLE=direct; TOKENS=64 ;;
    1) STYLE=structured; TOKENS=384 ;;
    2) STYLE=evidence_first; TOKENS=384 ;;
    *) exit 2 ;;
esac
OUT="results/qwen_gold_${STYLE}.jsonl"
nvidia-smi --query-gpu=name,memory.total --format=csv
"$PY" scripts/run_reasoning_eval.py --questions-zip ../questions.json.zip \
    --split results/step4_split.json --model-path "$MODEL" \
    --model-family qwen --model-id Qwen/Qwen3-30B-A3B-Instruct-2507 \
    --evidence-mode gold --prompt-style "$STYLE" \
    --max-input-tokens 8192 --max-new-tokens "$TOKENS" --output "$OUT"
python3 scripts/score_predictions.py "$OUT" --split results/step4_split.json \
    --output "results/qwen_gold_${STYLE}_summary.json"
