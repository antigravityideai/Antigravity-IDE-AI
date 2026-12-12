import argparse
import json
from pathlib import Path
from .workspace_audit import validate_profile


def main() -> int:
    ap = argparse.ArgumentParser(description="Antigravity IDE workspace profile checker")
    ap.add_argument("--config", default="configs/ide_agent_profile.json")
    args = ap.parse_args()
    res = validate_profile(Path(args.config))
    print(json.dumps(res, indent=2))
    return 0 if res["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
