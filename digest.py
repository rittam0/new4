"""Summarize JSONL service logs without external dependencies."""
import argparse
from collections import Counter
import json
from typing import Iterable


def summarize(lines: Iterable[str]) -> dict:
    services = Counter()
    levels = Counter()
    malformed = 0
    for line in lines:
        if not line.strip():
            continue
        try:
            event = json.loads(line)
            if not isinstance(event, dict):
                raise ValueError("expected object")
            service = event.get("service")
            level = event.get("level")
            if not isinstance(service, str) or not service.strip():
                raise ValueError("missing service")
            if not isinstance(level, str) or not level.strip():
                raise ValueError("missing level")
            services[service.strip()] += 1
            levels[level.strip().upper()] += 1
        except (ValueError, TypeError):
            malformed += 1
    return {"valid": sum(services.values()), "malformed": malformed,
            "services": dict(sorted(services.items())),
            "levels": dict(sorted(levels.items()))}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", help="JSONL log file")
    args = parser.parse_args()
    with open(args.path, encoding="utf-8") as stream:
        print(json.dumps(summarize(stream), indent=2))


if __name__ == "__main__":
    main()
