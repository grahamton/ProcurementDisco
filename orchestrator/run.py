import json
import os
import sys
from orchestrator.router import Orchestrator


def main():
    if len(sys.argv) < 2:
        print("Usage: python -m orchestrator.run \"<prompt>\"")
        return 1
    prompt = " ".join(sys.argv[1:])
    base_path = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    orchestrator = Orchestrator(base_path)
    result = orchestrator.handle(prompt)
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
