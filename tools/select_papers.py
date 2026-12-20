"""Print an unranked selection of proof texts. Run with python -X utf8."""
from pathlib import Path
import json
import sys


def main():
    root = Path(__file__).resolve().parents[1]
    data = json.loads((root / "index.json").read_text(encoding="utf-8"))
    items = {q["id"].lower(): q for q in data["claims"]}
    names = [name.lower() for name in sys.argv[1:]]
    if not names or any(name not in items for name in names):
        raise SystemExit("Choose ID(s): " + " ".join(q["id"] for q in items.values()))
    paths = []
    for name in names:
        q = items[name]
        print(q["id"], q["claim"], "\n")
        if q.get("standalone"):
            paths.append(q["standalone"])
        for key in q["papers"] + q["read_with"] + q["compare"]:
            paths.append(data["documents"][key]["path"])
    for name in dict.fromkeys(paths):
        path = (root / name).resolve()
        if not path.is_relative_to(root) or path.suffix != ".md":
            raise ValueError("Expected a local proof file")
        print(f"\n<<< {name} >>>")
        print(path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
