#!/usr/bin/env python3
"""Deterministic, stratified 50-error and 10-correct direct-QA review packet."""

import argparse
import json
import random
import zipfile
from pathlib import Path


def rows_by_id(path: Path) -> dict[int, dict]:
    rows = [json.loads(line) for line in path.open() if line.strip()]
    out = {int(row["idx"]): row for row in rows}
    if len(out) != len(rows):
        raise ValueError(f"Duplicate IDs in {path}")
    return out


def sample_strata(candidates: list[int], flags: dict[int, bool], n: int,
                  randomizer: random.Random) -> list[int]:
    hit = [idx for idx in candidates if flags[idx]]
    miss = [idx for idx in candidates if not flags[idx]]
    randomizer.shuffle(hit)
    randomizer.shuffle(miss)
    chosen = hit[:n//2] + miss[:n-n//2]
    if len(chosen) < n:
        rest = [idx for idx in hit[n//2:] + miss[n-n//2:] if idx not in chosen]
        chosen += rest[:n-len(chosen)]
    if len(chosen) != n:
        raise ValueError(f"Only {len(chosen)} examples available, need {n}")
    return sorted(chosen)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--questions-zip", type=Path, required=True)
    p.add_argument("--split", type=Path, required=True)
    p.add_argument("--retrieval", type=Path, required=True)
    p.add_argument("--iterative-retrieval", type=Path, required=True)
    p.add_argument("--bm25-answers", type=Path, required=True)
    p.add_argument("--gold-answers", type=Path, required=True)
    p.add_argument("--iterative-answers", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--seed", type=int, default=20261118)
    args = p.parse_args()
    with zipfile.ZipFile(args.questions_zip) as archive:
        questions = {int(q["idx"]): q for q in json.load(archive.open("questions.json"))}
    ids = [int(idx) for idx in json.loads(args.split.read_text())["test_ids"]]
    retrieval = rows_by_id(args.retrieval)
    iterative_retrieval = rows_by_id(args.iterative_retrieval)
    bm25 = rows_by_id(args.bm25_answers)
    gold = rows_by_id(args.gold_answers)
    iterative = rows_by_id(args.iterative_answers)
    for name, rows in (("questions", questions), ("retrieval", retrieval),
                       ("iterative retrieval", iterative_retrieval),
                       ("bm25 answers", bm25), ("gold answers", gold),
                       ("iterative answers", iterative)):
        if set(ids) - set(rows):
            raise ValueError(f"{name} missing test IDs")
    flags = {idx: bool(retrieval[idx]["gold_any"]) for idx in ids}
    errors = [idx for idx in ids if bm25[idx]["prediction"] != questions[idx]["answer"]]
    correct = [idx for idx in ids if bm25[idx]["prediction"] == questions[idx]["answer"]]
    randomizer = random.Random(args.seed)
    selected = [("error", idx) for idx in sample_strata(errors, flags, 50, randomizer)]
    selected += [("correct", idx) for idx in sample_strata(correct, flags, 10, randomizer)]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w") as out:
        for status, idx in selected:
            q = questions[idx]
            record = {
                "idx": idx, "review_set": status,
                "state": q["state"], "question": q["question"],
                "gold_answer": q["answer"],
                "annotated_excerpts": q["statutes"],
                "one_shot_retrieval_gold_any": retrieval[idx]["gold_any"],
                "one_shot_retrieval_gold_all": retrieval[idx]["gold_all"],
                "one_shot_passages": [
                    {"idx": p["idx"], "citation": p["citation"], "shown_text": p["text"][:400]}
                    for p in retrieval[idx]["retrieved"][:10]
                ],
                "iterative_retrieval_gold_any": iterative_retrieval[idx]["gold_any"],
                "iterative_retrieval_gold_all": iterative_retrieval[idx]["gold_all"],
                "bm25_prediction": bm25[idx]["prediction"],
                "bm25_response": bm25[idx]["raw_response"],
                "gold_prediction": gold[idx]["prediction"],
                "gold_response": gold[idx]["raw_response"],
                "iterative_prediction": iterative[idx]["prediction"],
                "iterative_response": iterative[idx]["raw_response"],
                "manual_primary_category": None,
                "manual_citation_support": None,
                "manual_notes": None,
            }
            out.write(json.dumps(record, ensure_ascii=False) + "\n")
    print(json.dumps({"errors": 50, "correct": 10, "seed": args.seed,
                      "output": str(args.output)}))


if __name__ == "__main__":
    main()
