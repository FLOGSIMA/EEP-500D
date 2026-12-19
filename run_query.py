"""Run the original agent or baseline independently from the web interface."""
import argparse
import json
import os
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--method", choices=["agent", "baseline"], required=True)
    parser.add_argument("--question", required=True)
    parser.add_argument("--trace", action="store_true", help="include SQL/model traces")
    args = parser.parse_args()
    if not os.getenv("OPENAI_API_KEY"):
        parser.error("Set OPENAI_API_KEY in the environment first.")
    root = Path(os.getenv("CROSSDB_DATA_DIR", str(Path(__file__).resolve().parent)))
    if not all((root / name).is_file() for name in ("flights.db", "reference.db")):
        parser.error("Place the original flights.db and reference.db in the repository root.")
    from openai import OpenAI
    from crossdb import run_task

    result = run_task(
        {"id": "cli", "category": "interactive", "question": args.question},
        args.method,
        OpenAI(timeout=90, max_retries=2),
    )
    if result.get("infrastructure_error"):
        print("Model request failed; check API configuration.", file=sys.stderr)
        return 1
    if not args.trace:
        result.pop("trace", None)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
