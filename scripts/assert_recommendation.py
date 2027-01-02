from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description="Assert a skill appears in a recommendation result")
    parser.add_argument("result_path", type=Path)
    parser.add_argument("skill_id")
    args = parser.parse_args()

    result = json.loads(args.result_path.read_text(encoding="utf-8"))
    skills = set(result["matched_skills"]) | set(result["recommended_path"])
    if args.skill_id not in skills:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        raise SystemExit(f"Expected skill not found in recommendation: {args.skill_id}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
