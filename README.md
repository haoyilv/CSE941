# CSE941 Step 4: Housing Statute QA

## Final complete-evidence study — 30 November 2026

The [four-page final report](reports/final_report.pdf) covers the task, input and
output, data, training, architecture, prompts, resources, results, related work,
and limitations. The [bilingual 50-error / 10-correct case review](reports/gold_final_audit.html)
includes the supplied excerpts, model responses, and provisional Codex-assisted
annotations. Human legal adjudication remains necessary.

All final generation comparisons use the same 1,377 internal test questions and
complete released annotated excerpts. Rates below are percentages.

| Backbone and prompt | Accuracy | Yes precision | Yes recall | Yes F1 |
| --- | ---: | ---: | ---: | ---: |
| Gemma direct | 79.74 | 70.89 | 82.97 | 76.46 |
| Gemma answer-first explanation | 77.34 | 66.12 | 87.91 | 75.47 |
| Gemma evidence-first explanation | 78.79 | 75.92 | 68.13 | 71.81 |
| Gemma review of direct answer | 79.96 | 69.51 | 88.10 | 77.71 |
| Qwen direct | 68.63 | 56.64 | 89.01 | 69.23 |
| Qwen answer-first explanation | 66.01 | 54.45 | 87.36 | 67.09 |
| Qwen evidence-first explanation | 75.67 | 71.49 | 64.29 | 67.70 |

Gemma review fixes 32 answers and breaks 29, a net gain of three. The paired
question-group bootstrap interval for accuracy change is [-1.73, +2.30]
percentage points. This is an exploratory result on an internal split inspected
during development.

The audit targets cases with at most 1,800 characters of released excerpts and
samples 15 regressions, 35 persistent errors, five fixes, and five unchanged
correct answers using seed 941. Its counts describe that sample. See
[`results/gold_final_audit_summary.json`](results/gold_final_audit_summary.json).

With the public question ZIP at `../questions.json.zip`, recompute the final
comparisons and rebuild the case-review page with:

```bash
python3 scripts/compare_gold_reasoning.py --include-qwen --include-verify
python3 scripts/make_gold_audit.py
pdflatex -interaction=nonstopmode -halt-on-error -output-directory reports reports/final_report.tex
```

The Qwen preparation and generation jobs are `jobs/prepare_qwen.sbatch` and
`jobs/qwen_gold_reasoning.sbatch`. Gemma review uses
`jobs/gemma_gold_verify.sbatch`. Model weights and the full retrieval corpus
are downloaded separately. The earlier course stages follow below.

This repository contains our HousingQA data reader and an initial **trained**
Yes/No model. It uses a frozen Gemma 4 26B A4B backbone to represent each
question, then trains a PyTorch linear classifier on those vectors. The public
dataset is [reglab/housing_qa](https://huggingface.co/datasets/reglab/housing_qa).

## Data reader and representations

`scripts/housing_data.py` reads `questions.json` from `questions.json.zip`,
validates question IDs and Yes/No labels, and emits a reproducible internal
train/test split (`results/step4_split.json`). The split keeps each
`question_group` wholly on one side to reduce template leakage.

- **X:** Jurisdiction plus natural-language question. The Gemma tokenizer
  produces token IDs; the frozen model's final-token hidden state supplies a
  2,816-dimensional feature vector. Annotated statutes and answer labels are
  not included in X.
- **Y:** Binary label, `No = 0` or `Yes = 1`.
- **Learner:** A trainable linear classifier on standardized frozen Gemma
  vectors. Standardization parameters are computed from training data only.
- **Libraries:** PyTorch, Hugging Face Transformers, Accelerate, Python
  standard library.

The released HousingQA questions are designated a test collection by the
dataset authors, and there is no official training split. Our 5,476/1,377
split is **for this course assignment**; its accuracy is not comparable to the
paper's official benchmark result.

## Measured results

| Split | Questions | Accuracy | Balanced accuracy | Yes F1 | Majority-No baseline |
| --- | ---: | ---: | ---: | ---: | ---: |
| Train | 5,476 | 89.7% | 87.0% | 83.9% | 65.9% |
| Test | 1,377 | 66.7% | 63.2% | 52.5% | 60.3% |

The train/test gap indicates limited generalization to unseen question groups.
Full counts and confusion matrices are in
[`results/step4_probe_summary.json`](results/step4_probe_summary.json). The
[methods report](docs/step4_initial_model.md) gives more detail. This is a
question-only first model; retrieval and multi-hop reasoning are later stages.

## Reproduction

Download the public `questions.json.zip` and Gemma model weights separately.
On an HPCC node with a compatible A100 GPU and a Python environment containing
PyTorch, Transformers, and Accelerate, first create the split:

```bash
python3 scripts/housing_data.py --questions-zip /path/to/questions.json.zip --output results/step4_split.json
```

Then extract question vectors and train the classifier:

```bash
python3 scripts/extract_gemma_features.py --questions-zip /path/to/questions.json.zip --model-path /path/to/gemma-4-26B-A4B-it --output results/step4_gemma_features.jsonl
python3 scripts/train_gemma_probe.py --questions-zip /path/to/questions.json.zip --split results/step4_split.json --features results/step4_gemma_features.jsonl --output results/step4_probe_summary.json
```

`jobs/gemma_step4_probe.sbatch` is the HPCC job used for our run; adjust its
account, virtual environment, model, and data paths on another cluster. Model
weights, original data, and the 50 MB frozen-feature cache are intentionally
excluded from Git.

## Step 5: statutory evidence comparison

Using the same internal split and frozen Gemma features, we trained separate
linear heads on question-only, bounded annotated-statute, and top-10 BM25
statute inputs. Test accuracy was **66.7%**, **65.1%**, and **69.0%**,
respectively. BM25 input gave a net gain of 31 correct answers over the
question-only input. BM25 retrieved every annotated statute ID for 16.5% of
test questions. These are classifier results, not direct LLM legal answers;
the evidence conditions also contain very different amounts of text.

The [Step 5 report](docs/step5_evidence_comparison.md) gives the paired counts,
retrieval diagnostics, and limitations. Summary files and per-question
predictions are in `results/`. `scripts/build_index.py`,
`scripts/evaluate_retrieval.py`, and `scripts/compare_step5.py` provide the
retrieval and comparison code. The full statute index, retrieved text, and
feature caches remain on HPCC because they are large and can be regenerated
from the public dataset.

### Complete annotated-excerpt update

We reran the annotated-evidence condition with **all released excerpts**, with
no 400-character cap or input truncation. An independent audit verified all
6,853 inputs and found zero truncated examples. Test accuracy rose from the
earlier capped result of 65.1% to **69.6%** (959/1,377; Yes F1 60.2%). This is
40 more correct answers than question-only and nine more than the BM25-input
classifier. See the [complete-evidence report](docs/step5_complete_gold_results.md)
and [`results/step5_gold_full_comparison.json`](results/step5_gold_full_comparison.json).

## Direct QA and iterative retrieval

`scripts/run_reasoning_eval.py` evaluates Gemma's generated Yes/No answers on
the same 1,377 internal test questions with no evidence, the top ten local BM25
statutes, or complete annotated excerpts. A structured prompt additionally
asks for the controlling rule, its application, and evidence gaps. The first
three direct-answer conditions are complete: **61.9%** without evidence,
**67.8%** with one-shot BM25 evidence, and **79.7%** with complete annotated
excerpts. The completed structured conditions score **66.6%** with BM25 and
**77.3%** with complete annotations. These numbers are distinct from the
trained linear-probe results above.

`scripts/generate_followup_queries.py` reads the first five BM25 statutes and
asks Gemma for a targeted second search. `scripts/retrieve_followup.py`
combines five first-hop and five new second-hop statutes. On the test questions,
the number with at least one annotated ID in the ten passages increased from
546 to 660; the number with all annotated IDs increased from 227 to 286.
With the same structured prompt, final accuracy changes from **66.6%** to
**67.0%**, with 69 fixes and 64 regressions. The scripts and Slurm job files
in `jobs/` reproduce these experiments on HPCC.
