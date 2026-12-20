"""Extract papers by review ID. Example: python -X utf8 pick.py T14 U10"""
import json
import sys
from pathlib import Path

def main():
    root = Path(__file__).resolve().parent
    index = json.loads((root / "index.json").read_text(encoding="utf-8"))
    items = {q["id"].lower(): q for q in index["claims"]}
    todo = [s.lower() for s in sys.argv[1:]]
    if not todo or not all(s in items for s in todo):
        raise SystemExit("Use one or more IDs: " + " ".join(q["id"] for q in items.values()))
    docs = []
    for s in todo:
        q = items[s]
        print(q["id"], q["claim"], "\n")
        docs.extend(q["papers"] + q["read_with"] + q["compare"])
    for k in dict.fromkeys(docs):
        if k not in index["documents"] or len(k) != 3 or not k.isalnum():
            raise ValueError("Unknown material ID")
        p = root / "papers" / (k + ".md")
        print(f"\n<<< papers/{k}.md >>>")
        print(p.read_text(encoding="utf-8"))

if __name__ == "__main__":
    main()
