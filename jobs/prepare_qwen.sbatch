#!/bin/bash -login
#SBATCH -A wang-compbio
#SBATCH --time=04:00:00
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4
#SBATCH --mem=16G
#SBATCH --job-name=housing_qwen_setup
#SBATCH --output=results/logs/qwen-setup-%j.out
set -euo pipefail
cd "${SLURM_SUBMIT_DIR:?Submit from the project root}"
unset PYTHONPATH
export TOKENIZERS_PARALLELISM=false
PY=../gemma_venv/bin/python
"$PY" scripts/download_qwen.py
export HF_HUB_OFFLINE=1
for STYLE in direct structured evidence_first; do
    "$PY" scripts/run_reasoning_eval.py --questions-zip ../questions.json.zip \
        --split results/step4_split.json --model-path ../models/Qwen3-30B-A3B-Instruct-2507 \
        --model-family qwen --evidence-mode gold --prompt-style "$STYLE" \
        --max-input-tokens 8192 --preflight-only --output results/qwen_preflight_unused.jsonl
done
