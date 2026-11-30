#!/usr/bin/env python3
"""Local LLM QA on a fixed HousingQA split with auditable evidence inputs."""

import argparse
import hashlib
import json
import re
import time
from pathlib import Path

import torch
from transformers import AutoModelForCausalLM, AutoModelForMultimodalLM, AutoProcessor, AutoTokenizer

from qa_common import load_questions, load_retrieval, parse_answer


def build_prompt(question: dict, evidence_mode: str, prompt_style: str,
                 retrieval: dict[int, dict], top_k: int, bm25_chars: int,
                 draft: str | None = None) -> tuple[str, list[dict]]:
    start = (
        f"Consider statutory housing law in {question['state']} around 2021.\n"
        f"Question: {question['question']}\n"
    )
    passages = []
    if evidence_mode == "gold":
        passages = [
            {"idx": str(p["statute_idx"]), "citation": p["citation"],
             "text": p["excerpt"]}
            for p in question["statutes"]
        ]
    elif evidence_mode == "bm25":
        passages = [
            {"idx": str(p["idx"]), "citation": p["citation"],
             "text": p["text"][:bm25_chars]}
            for p in retrieval[question["idx"]]["retrieved"][:top_k]
        ]
    if evidence_mode != "none":
        start += "Statutory evidence:\n"
        for i, passage in enumerate(passages, 1):
            start += f"[{i}] {passage['citation']}\n{passage['text']}\n\n"
    if prompt_style == "direct":
        instruction = "Respond with exactly one line: 'Final answer: Yes' or 'Final answer: No'. Do not explain."
    elif prompt_style == "verify":
        if draft not in {"Yes", "No"}:
            raise ValueError("Verification requires a valid draft answer")
        instruction = (
            f"A previous model proposed this answer: {draft}.\n"
            "Review that proposal against the supplied statutes and the exact question. "
            "Check relevant conditions, exceptions, definitions, and procedural stages. "
            "For questions about whether a rule exists, a qualifying situation can establish "
            "that it exists; do not add an exclusivity or universality requirement unless asked. "
            "For questions demanding explicit terminology, check that demand. "
            "Accept a conclusion supported by combining provisions, without inventing missing law. "
            "Keep or revise the proposal based on the evidence. Your FIRST line must be exactly "
            "'Final answer: Yes' or 'Final answer: No'. Then cite excerpt numbers and explain "
            "the decisive support or missing support in at most 75 words."
        )
    elif prompt_style == "evidence_first":
        instruction = (
            "Decide the exact proposition in the question using only the supplied excerpts. "
            "Before deciding, check the actor, action, procedural stage, and scope of the question. "
            "Distinguish a permission from a requirement. Apply relevant definitions and exceptions. "
            "For an explicit-wording question check the specified wording; for other questions "
            "allow support from combining the excerpts. Consider evidence both for and against. "
            "In at most 75 words cite the controlling excerpt number(s), give the decisive condition "
            "or gap and how it bears on the proposition. Then give your best binary decision on a "
            "separate last line, exactly 'Final answer: Yes' or 'Final answer: No'."
        )
    else:
        instruction = (
            "Answer the binary benchmark question. Your FIRST line must be exactly "
            "'Final answer: Yes' or 'Final answer: No'. Never put 'Uncertain' in that line. "
            "Then give a short, evidence-grounded explanation (at most 120 words total). "
            "Identify the controlling rule, relevant definition, exception, or cross-reference "
            "when present, and apply it to the exact question. Cite supplied excerpt numbers "
            "such as [1]. Do not invent a legal rule. If the excerpts are insufficient, "
            "say so in the Evidence gap line, while still making a tentative Yes/No prediction. "
            "Use this format:\n"
            "Final answer: <Yes or No>\n"
            "Rule: <rule and excerpt citation, or missing>\n"
            "Application: <conditions and exceptions applied to the question>\n"
            "Evidence gap: <none or missing legal support>"
        )
    return start + instruction, passages


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--questions-zip", type=Path, required=True)
    p.add_argument("--split", type=Path, required=True)
    p.add_argument("--retrieval", type=Path)
    p.add_argument("--model-path", type=Path, required=True)
    p.add_argument("--model-family", choices=["gemma", "qwen"], default="gemma")
    p.add_argument("--model-id", help="Public model ID for result provenance")
    p.add_argument("--evidence-mode", choices=["none", "gold", "bm25"], required=True)
    p.add_argument("--prompt-style", choices=["direct", "structured", "evidence_first", "verify"], required=True)
    p.add_argument("--draft-predictions", type=Path)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--top-k", type=int, default=10)
    p.add_argument("--bm25-chars", type=int, default=400)
    p.add_argument("--retrieval-strategy", choices=["one_shot", "iterative"],
                   default="one_shot")
    p.add_argument("--max-input-tokens", type=int, default=8192)
    p.add_argument("--max-new-tokens", type=int, default=384)
    p.add_argument("--limit", type=int)
    p.add_argument("--preflight-only", action="store_true")
    args = p.parse_args()
    model_id = args.model_id or (
        "google/gemma-4-26B-A4B-it" if args.model_family == "gemma"
        else "Qwen/" + args.model_path.name
    )
    if args.evidence_mode == "bm25" and args.retrieval is None:
        raise SystemExit("--retrieval is required for BM25 evidence")
    if args.prompt_style == "verify" and args.draft_predictions is None:
        raise SystemExit("--draft-predictions is required for verification")
    split = json.loads(args.split.read_text())
    selected = {int(idx) for idx in split["test_ids"]}
    questions = [q for q in load_questions(args.questions_zip) if q["idx"] in selected]
    if len(questions) != len(selected):
        raise ValueError("Some test IDs are absent from the questions file")
    if args.limit is not None:
        questions = questions[:args.limit]
    drafts = load_retrieval(args.draft_predictions) if args.draft_predictions else {}
    if args.prompt_style == "verify":
        for q in questions:
            draft = drafts.get(q["idx"])
            if draft is None or draft.get("prediction") not in {"Yes", "No"}:
                raise ValueError(f"Missing valid draft for question {q['idx']}")
            if draft.get("question") != q["question"] or draft.get("evidence_mode") != args.evidence_mode:
                raise ValueError(f"Draft question or evidence condition mismatch for {q['idx']}")
    draft_digest = hashlib.sha256(args.draft_predictions.read_bytes()).hexdigest() if args.draft_predictions else None
    retrieval = load_retrieval(args.retrieval) if args.evidence_mode == "bm25" else {}
    if args.evidence_mode == "bm25" and any(q["idx"] not in retrieval for q in questions):
        raise ValueError("Missing BM25 result for one or more test questions")
    processor_class = AutoProcessor if args.model_family == "gemma" else AutoTokenizer
    processor = processor_class.from_pretrained(args.model_path, local_files_only=True)
    pending = []
    seen = set()
    if args.output.exists() and not args.preflight_only:
        with args.output.open() as source:
            for line in source:
                row = json.loads(line)
                if row["idx"] in seen:
                    raise ValueError("Duplicate question ID in existing output")
                if (row["evidence_mode"] != args.evidence_mode
                    or row["prompt_style"] != args.prompt_style
                    or row["model_requested"] != model_id
                    or row.get("retrieval_strategy", "one_shot") != args.retrieval_strategy):
                    raise ValueError("Existing output uses a different experiment condition")
                if row.get("draft_sha256") != draft_digest:
                    raise ValueError("Existing output uses different draft predictions")
                seen.add(row["idx"])
    lengths = []
    for q in questions:
        prompt, passages = build_prompt(
            q, args.evidence_mode, args.prompt_style, retrieval, args.top_k, args.bm25_chars,
            drafts[q["idx"]]["prediction"] if drafts else None,
        )
        messages = [
            {"role": "system", "content": "Answer the legal benchmark question carefully. Distinguish the specified jurisdiction from other jurisdictions."},
            {"role": "user", "content": prompt},
        ]
        input_ids = processor.apply_chat_template(
            messages, tokenize=True, add_generation_prompt=True,
            enable_thinking=False, return_dict=True, return_tensors="pt",
        )
        length = input_ids["input_ids"].shape[-1]
        lengths.append(length)
        if length > args.max_input_tokens:
            raise ValueError(f"Question {q['idx']} has {length} tokens, above {args.max_input_tokens}")
        if q["idx"] not in seen:
            pending.append((q, messages, passages, length))
    if args.preflight_only:
        print(json.dumps({"n": len(questions), "min_tokens": min(lengths),
                          "max_tokens": max(lengths), "mean_tokens": sum(lengths)/len(lengths),
                          "evidence_mode": args.evidence_mode,
                          "prompt_style": args.prompt_style}, indent=2))
        return
    if not torch.cuda.is_available():
        raise SystemExit("A CUDA GPU is required for generation")
    model_class = AutoModelForMultimodalLM if args.model_family == "gemma" else AutoModelForCausalLM
    model = model_class.from_pretrained(
        args.model_path, dtype=torch.bfloat16, device_map="auto", low_cpu_mem_usage=True
    ).eval()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    run_info = {
        "model_id": model_id, "model_family": args.model_family,
        "torch_version": torch.__version__, "cuda_version": torch.version.cuda,
        "gpu": torch.cuda.get_device_name(),
        "gpu_memory_bytes": torch.cuda.get_device_properties(0).total_memory,
        "device_map": {str(k): str(v) for k, v in
                       getattr(model, "hf_device_map", {"": model.device}).items()},
        "do_sample": False, "max_new_tokens": args.max_new_tokens,
        "max_input_tokens": args.max_input_tokens,
        "model_config_sha256": hashlib.sha256((args.model_path / "config.json").read_bytes()).hexdigest(),
    }
    args.output.with_suffix(".run.json").write_text(json.dumps(run_info, indent=2) + "\n")
    start = time.monotonic()
    with args.output.open("a") as out, torch.inference_mode():
        for i, (q, messages, passages, length) in enumerate(pending, 1):
            inputs = processor.apply_chat_template(
                messages, tokenize=True, return_dict=True, return_tensors="pt",
                add_generation_prompt=True, enable_thinking=False,
            ).to(model.device)
            if inputs["input_ids"].shape[-1] != length:
                raise ValueError(f"Prompt length changed for question {q['idx']}")
            question_start = time.monotonic()
            output_ids = model.generate(
                **inputs, max_new_tokens=args.max_new_tokens, do_sample=False
            )
            raw = processor.decode(output_ids[0][length:], skip_special_tokens=True)
            prediction = parse_answer(raw)
            if args.prompt_style == "evidence_first":
                verdict = re.fullmatch(r"Final answer:\s*(Yes|No)\.?", raw.strip().split("\n")[-1].strip(), re.I)
                prediction = verdict.group(1).capitalize() if verdict else None
            record = {
                "idx": q["idx"], "state": q["state"], "question": q["question"],
                "gold_answer": q["answer"], "prediction": prediction,
                "raw_response": raw,
                "model_requested": model_id,
                "evidence_mode": args.evidence_mode, "prompt_style": args.prompt_style,
                "retrieval_strategy": args.retrieval_strategy,
                "evidence_ids": [p["idx"] for p in passages],
                "evidence_citations": [p["citation"] for p in passages],
                "bm25_chars": args.bm25_chars if args.evidence_mode == "bm25" else None,
                "input_tokens": length,
                "output_tokens": int(output_ids.shape[-1] - length),
                "generation_seconds": time.monotonic() - question_start,
                "prompt_sha256": hashlib.sha256(json.dumps(messages, ensure_ascii=False).encode()).hexdigest(),
                "draft_prediction": drafts[q["idx"]]["prediction"] if drafts else None,
                "draft_sha256": draft_digest,
                "error": None,
            }
            out.write(json.dumps(record, ensure_ascii=False) + "\n")
            out.flush()
            if i % 25 == 0 or i == len(pending):
                print(f"{len(seen)+i}/{len(questions)} elapsed={time.monotonic()-start:.1f}s", flush=True)


if __name__ == "__main__":
    main()
