#!/usr/bin/env python3
"""Download the fixed Qwen checkpoint used in the complete-evidence comparison."""

import json
import shutil
from pathlib import Path

from huggingface_hub import HfApi, snapshot_download


MODEL = "Qwen/Qwen3-30B-A3B-Instruct-2507"
REVISION = "0d7cf23991f47feeb3a57ecb4c9cee8ea4a17bfe"
DESTINATION = Path(__file__).resolve().parents[2] / "models" / MODEL.split("/")[1]
PATTERNS = ["*.safetensors", "*.json", "*.jinja", "*.txt", "*.md"]


def main():
    info = HfApi().model_info(MODEL, revision=REVISION, files_metadata=True)
    weight_files = [f for f in info.siblings if f.rfilename.endswith(".safetensors")]
    total = sum(f.size for f in weight_files)
    DESTINATION.mkdir(parents=True, exist_ok=True)
    print(json.dumps({"model": MODEL, "revision": REVISION,
                      "weight_bytes": total, "destination": str(DESTINATION)}), flush=True)
    if shutil.disk_usage(DESTINATION).free < total + 5_000_000_000:
        raise SystemExit("Insufficient filesystem space for the model")
    snapshot_download(
        MODEL, revision=REVISION, local_dir=DESTINATION,
        allow_patterns=PATTERNS, max_workers=4,
    )
    for item in weight_files:
        path = DESTINATION / item.rfilename
        if not path.is_file() or path.stat().st_size != item.size:
            raise RuntimeError(f"Incomplete model shard {item.rfilename}")
    (DESTINATION / "download_provenance.json").write_text(
        json.dumps({"model": MODEL, "revision": REVISION,
                    "weight_bytes": total}, indent=2) + "\n"
    )
    print("All model shards verified by file size.", flush=True)


if __name__ == "__main__":
    main()
