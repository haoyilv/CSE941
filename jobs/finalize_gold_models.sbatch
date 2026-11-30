#!/bin/bash -login
#SBATCH -A wang-compbio
#SBATCH --time=00:20:00
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=4G
#SBATCH --job-name=housing_gold_compare
#SBATCH --output=results/logs/gold-models-compare-%j.out
set -euo pipefail
cd "${SLURM_SUBMIT_DIR:?Submit from the project root}"
unset PYTHONPATH
python3 scripts/compare_gold_reasoning.py --include-qwen
