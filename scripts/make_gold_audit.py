#!/usr/bin/env python3
"""Reproduce the targeted gold-evidence audit and render bilingual case notes."""

import csv
import html
import json
import random
from collections import Counter
from pathlib import Path

from qa_common import load_questions, load_retrieval

ROOT = Path(__file__).resolve().parent.parent


def main():
    questions = {q["idx"]: q for q in load_questions(ROOT.parent / "questions.json.zip")}
    direct = load_retrieval(ROOT / "results/directqa_gold_direct.jsonl")
    verify = load_retrieval(ROOT / "results/directqa_gold_verify.jsonl")
    rng = random.Random(941)
    strata = [((True, False), 15, "regression"), ((False, False), 35, "persistent_error"),
              ((False, True), 5, "fixed"), ((True, True), 5, "both_correct")]
    packet = []
    for condition, count, name in strata:
        eligible = []
        for i in sorted(direct):
            q = questions[i]
            if sum(len(s["excerpt"]) for s in q["statutes"]) > 1800:
                continue
            outcomes = (direct[i]["prediction"] == q["answer"], verify[i]["prediction"] == q["answer"])
            if outcomes == condition:
                eligible.append(i)
        for i in rng.sample(eligible, count):
            q = questions[i]
            packet.append({
                "idx": i, "stratum": name, "question_group": q["question_group"],
                "state": q["state"], "question": q["question"], "gold_answer": q["answer"],
                "direct_answer": direct[i]["prediction"], "verify_answer": verify[i]["prediction"],
                "verify_response": verify[i]["raw_response"], "statutes": q["statutes"],
                "caveats": q["caveats"],
            })
    with (ROOT / "results/gold_final_audit_annotations.tsv").open() as source:
        annotations = list(csv.DictReader(source, delimiter="\t"))
    by_id = {int(r["idx"]): r for r in annotations}
    if len(by_id) != 60 or set(by_id) != {r["idx"] for r in packet}:
        raise ValueError("Audit annotation IDs do not match the fixed sample")
    reviewed = [{**r, **{k: v for k, v in by_id[r["idx"]].items() if k != "idx"}} for r in packet]
    for name, rows in [("packet", packet), ("review", reviewed)]:
        (ROOT / f"results/gold_final_audit_{name}.jsonl").write_text(
            "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)
        )
    summary = {
        "reviewer": "Codex-assisted evidence review, provisional annotations requiring human legal adjudication",
        "seed": 941, "eligibility": "Total released statute-excerpt length at most 1800 characters",
        "sampling": {name: count for _, count, name in strata},
        "purpose": "Targeted diagnosis, no population prevalence estimates",
        "error_dispositions": dict(Counter(r["disposition"] for r in reviewed[:50])),
        "error_categories": dict(Counter(r["category"] for r in reviewed[:50])),
        "correct_dispositions": dict(Counter(r["disposition"] for r in reviewed[50:])),
    }
    (ROOT / "results/gold_final_audit_summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    esc = html.escape
    parts = [
        '<!doctype html><html lang="en"><meta charset="utf-8"><title>Gold-evidence case review</title>',
        '<style>body{max-width:950px;margin:36px auto;font:16px/1.5 sans-serif;padding:0 18px}'
        'article{border-top:1px solid #bbb;padding:16px 0}pre{white-space:pre-wrap}'
        'blockquote{background:#f2f4f7;padding:12px;margin:12px 0}h1,h2{line-height:1.2}</style>',
        '<h1>Complete annotated evidence — 50 errors and 10 correct cases</h1>',
        '<p>Codex-assisted review of supplied 2021 benchmark excerpts. Provisional annotations '
        'require human legal adjudication. Error labels are review categories developed for this '
        'project. Correctness is scored against released labels.</p>',
        '<p>Seed 941. Eligible cases have at most 1,800 characters of annotated excerpts. '
        'The targeted sample contains 15 verification regressions, 35 persistent errors, '
        'five fixes and five unchanged correct cases. Counts describe this sample.</p>',
        '<p>50 errors — 26 apparent reasoning failures and 24 cases with unresolved scope or '
        'evidence interpretation. Ten correct cases — eight supported and two with weak reasoning.</p>',
        '<h2>English review</h2>',
    ]
    for r in reviewed:
        parts.append(f'<article><h3>{r["idx"]} · {esc(r["state"])} · {esc(r["stratum"])}</h3>'
                     f'<p>{esc(r["question"])}</p><p>Label {r["gold_answer"]} · '
                     f'Direct {r["direct_answer"]} · Review {r["verify_answer"]}</p>'
                     f'<p>{esc(r["category"])} · {esc(r["disposition"])}</p>'
                     f'<p>{esc(r["note_en"])}</p><details><summary>Evidence and model response</summary>'
                     f'<pre>{esc(r["verify_response"])}</pre>')
        for s in r["statutes"]:
            parts.append(f'<blockquote><b>{esc(s["citation"])}</b><br>{esc(s["excerpt"])}</blockquote>')
        parts.append(f'<p>Dataset caveats {esc(str(r["caveats"]))}</p></details></article>')
    parts.append('<h2 lang="zh">中文逐题说明</h2><p>以下为同一批六十题。分类由本项目制定，'
                 '属于 Codex 辅助审查，仍需人工法律核验。抽样偏向短摘录并按复核变化分层，'
                 '数量不能推算为整个测试集的错误比例。</p>')
    for r in reviewed:
        parts.append(f'<article lang="zh"><h3>{r["idx"]} · {esc(r["state"])}</h3>'
                     f'<p>标签 {r["gold_answer"]}，原答案 {r["direct_answer"]}，'
                     f'复核答案 {r["verify_answer"]}</p><p>{esc(r["note_zh"])}</p></article>')
    parts.append('</html>')
    reports = ROOT / "reports"
    reports.mkdir(exist_ok=True)
    (reports / "gold_final_audit.html").write_text("\n".join(parts))
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
