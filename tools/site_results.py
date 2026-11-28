"""Generate the project-page data directly from the paper's four main tables."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    tables = {}
    for line in (ROOT / "paper/main-results.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            title = line[3:].strip()
            table = {"columns": [], "rows": []}
            tables[title] = table
        elif line.startswith("|"):
            row = [cell.strip().replace("**", "") for cell in line.strip("|").split("|")]
            if row[0] == "Method":
                table["columns"] = row
            elif row[0].startswith(("-", "*")):
                continue
            else:
                table["rows"].append(row)
    assert len(tables) == 4 and all(len(t["rows"]) == 10 and len(t["columns"]) == 9
                                    and all(len(r) == 9 for r in t["rows"]) for t in tables.values())
    (ROOT / "docs/results.json").write_bytes((json.dumps(tables, ensure_ascii=False, indent=2) + "\n").encode())


if __name__ == "__main__":
    main()
