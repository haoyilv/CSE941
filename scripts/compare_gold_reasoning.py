#!/usr/bin/env python3
"""Compare complete-evidence predictions on the fixed internal test set."""

import argparse
import json
import random
from collections import Counter, defaultdict
from pathlib import Path

from qa_common import load_questions


ROOT = Path(__file__).resolve().parent.parent


def metrics(rows):
    counts = Counter((r["gold_answer"], r["prediction"]) for r in rows)
    tp, tn = counts["Yes", "Yes"], counts["No", "No"]
    fp = counts["No", "Yes"]
    yes = sum(r["gold_answer"] == "Yes" for r in rows)
    precision = tp / (tp + fp) if tp + fp else 0
    recall = tp / yes if yes else 0
    return {
        "n": len(rows), "correct": tp + tn,
        "accuracy": (tp + tn) / len(rows),
        "yes_precision": precision, "yes_recall": recall,
        "yes_f1": 2 * precision * recall / (precision + recall) if precision + recall else 0,
        "false_yes": fp, "missed_yes": yes - tp,
        "invalid": sum(r["prediction"] not in {"Yes", "No"} for r in rows),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--include-qwen", action="store_true")
    parser.add_argument("--include-verify", action="store_true")
    args = parser.parse_args()
    expected = set(json.loads((ROOT / "results/step4_split.json").read_text())["test_ids"])
    questions = {q["idx"]: q for q in load_questions(ROOT.parent / "questions.json.zip")}
    conditions = {}
    filenames = {style: f"directqa_gold_{style}.jsonl"
                 for style in ("direct", "structured", "evidence_first")}
    if args.include_qwen:
        filenames.update({f"qwen_{style}": f"qwen_gold_{style}.jsonl"
                          for style in ("direct", "structured", "evidence_first")})
    if args.include_verify:
        filenames["verify"] = "directqa_gold_verify.jsonl"
    for style, filename in filenames.items():
        path = ROOT / "results" / filename
        rows = [json.loads(line) for line in path.read_text().splitlines()]
        by_id = {r["idx"]: r for r in rows}
        if len(by_id) != len(rows) or set(by_id) != expected:
            raise ValueError(f"Duplicate or mismatched IDs in {path}")
        for i, row in by_id.items():
            q = questions[i]
            if row["gold_answer"] != q["answer"]:
                raise ValueError(f"Label mismatch for {i}")
            if row["evidence_ids"] != [str(p["statute_idx"]) for p in q["statutes"]]:
                raise ValueError(f"Evidence ID mismatch for {i}")
        conditions[style] = by_id
    result = {"n": len(expected), "conditions": {}, "paired_vs_direct": {}}
    for style, rows in conditions.items():
        result["conditions"][style] = metrics(list(rows.values()))
        if style == "direct":
            continue
        gained, lost = [], []
        group_differences = defaultdict(list)
        for i in sorted(expected):
            a = conditions["direct"][i]["prediction"] == questions[i]["answer"]
            b = rows[i]["prediction"] == questions[i]["answer"]
            if b and not a:
                gained.append(i)
            if a and not b:
                lost.append(i)
            group_differences[str(questions[i]["question_group"])].append(int(b) - int(a))
        groups = list(group_differences.values())
        rng = random.Random(941)
        differences = []
        for _ in range(2000):
            selected = rng.choices(groups, k=len(groups))
            differences.append(sum(map(sum, selected)) / sum(map(len, selected)))
        differences.sort()
        result["paired_vs_direct"][style] = {
            "gained": len(gained), "lost": len(lost), "net_gain": len(gained) - len(lost),
            "gained_ids": gained, "lost_ids": lost,
            "accuracy_difference": (len(gained) - len(lost)) / len(expected),
            "group_bootstrap_95_percent_interval": [differences[49], differences[1949]],
            "bootstrap_seed": 941, "bootstrap_replicates": 2000,
        }
    result["interpretation"] = (
        "Internal test set previously inspected during method development. "
        "New prompts are exploratory. Bootstrap resamples question groups. "
        "Annotated excerpts may omit legal context despite having no input truncation."
    )
    slices = {}
    for style, rows in conditions.items():
        buckets = defaultdict(list)
        for i, row in rows.items():
            q = questions[i]
            buckets["question_group/" + str(q["question_group"])].append(row)
            count = len(q["statutes"])
            buckets["excerpt_count/" + ("3+" if count >= 3 else str(count))].append(row)
            has_caveat = any(str(x).strip() for x in q.get("caveats", []))
            buckets["caveat_present/" + str(has_caveat)].append(row)
        slices[style] = {key: metrics(values) for key, values in sorted(buckets.items())}
    stem = "gold_multimodel" if args.include_qwen else "gold_reasoning"
    if args.include_verify:
        stem += "_verified"
    (ROOT / f"results/{stem}_slices.json").write_text(json.dumps(slices, indent=2) + "\n")
    output = ROOT / f"results/{stem}_comparison.json"
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result["conditions"], indent=2))
    print(json.dumps({k: {n: v for n, v in values.items() if not n.endswith("_ids")}
                      for k, values in result["paired_vs_direct"].items()}, indent=2))


if __name__ == "__main__":
    main()
