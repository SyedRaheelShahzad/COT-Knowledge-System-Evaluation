from pathlib import Path
import csv, json, hashlib

def read_csv(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))

def unique(rows, key):
    out = {}
    for row in rows:
        value = row[key]
        if not value or value in out:
            raise ValueError(f"Missing or duplicate {key}: {value!r}")
        out[value] = row
    return out

def manifest():
    return json.loads(Path(__file__).with_name("manifest.json").read_text(encoding="utf-8"))

def table_meta(dataset, table):
    matches = [t for t in manifest()["datasets"][dataset]["tables"] if t["name"] == table]
    if len(matches) != 1:
        raise ValueError("Unknown table")
    return matches[0]

def checked_table(root, dataset, table):
    spec = table_meta(dataset, table)
    root = Path(root)
    path = root / dataset / spec["csv"]
    if not path.is_file():
        path = root / spec["csv"]
    if hashlib.sha256(path.read_bytes()).hexdigest() != spec["csv_sha256"]:
        raise ValueError(f"CSV checksum mismatch: {path}")
    with path.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames != spec["columns"]:
            raise ValueError(f"Column mismatch: {path}")
        rows = list(reader)
    if len(rows) != spec["rows"]:
        raise ValueError(f"Record count mismatch: {path}")
    return rows

def show(obj):
    print(json.dumps(obj, ensure_ascii=False, indent=2))
