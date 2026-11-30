#!/bin/bash -login
#SBATCH -A wang-compbio
#SBATCH -p general
#SBATCH --time=02:00:00
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4
#SBATCH --mem=32G
#SBATCH --job-name=housing_finalize
#SBATCH --output=results/logs/reasoning-finalize-%j.out
set -euo pipefail
cd /mnt/ufs18/rs-027/compbio/wanglab/haoyi/CSE941/Multi-hop-statlaw
python3 scripts/compare_directqa.py \
  --split results/step4_split.json \
  --results-dir results \
  --retrieval results/step5_bm25_top10.jsonl \
  --output results/directqa_comparison.json
python3 scripts/compare_iterative.py \
  --split results/step4_split.json \
  --one-shot-retrieval results/step5_bm25_top10.jsonl \
  --iterative-retrieval results/step5_iterative_top10.jsonl \
  --one-shot-predictions results/directqa_bm25_structured.jsonl \
  --iterative-predictions results/directqa_iterative_structured.jsonl \
  --output results/iterative_comparison.json
python3 scripts/make_reasoning_audit.py \
  --questions-zip ../questions.json.zip \
  --split results/step4_split.json \
  --retrieval results/step5_bm25_top10.jsonl \
  --iterative-retrieval results/step5_iterative_top10.jsonl \
  --bm25-answers results/directqa_bm25_structured.jsonl \
  --gold-answers results/directqa_gold_structured.jsonl \
  --iterative-answers results/directqa_iterative_structured.jsonl \
  --output results/reasoning_audit_packet_50_errors_10_correct.jsonl
