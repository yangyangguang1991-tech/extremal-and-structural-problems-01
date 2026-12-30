"""Read-only preflight for PC-MPCS volumes. Requires Python 3.10 or later."""
import argparse
import json
from pathlib import Path
import re
import sys
import unicodedata

KINDS = {"entries": ("ENTRY", ""), "objects": ("OBJECT", "O"),
         "families": ("FAMILY", "F"), "articles": ("ARTICLE", "A")}
LINKS = {"entry_ids": "entries", "object_ids": "objects",
         "family_ids": "families", "article_ids": "articles"}


def require(ok, why):
    if not ok:
        raise ValueError(why)


def key(value):
    require(isinstance(value, str) and value.strip(), "Expected a nonempty ID")
    return "".join(c for c in unicodedata.normalize("NFKD", value.strip()).lower()
                   if not unicodedata.combining(c))


def contained(root, parent, value):
    require(isinstance(value, str) and re.fullmatch(r"[\w. -]+(?:/[\w. -]+)*", value, re.ASCII)
            and not {".", ".."}.intersection(value.split("/")), f"Invalid path {value!r}")
    file = (parent / value).resolve()
    require(file.is_relative_to(root) and file.is_file(), f"Missing or outside volume: {file}")
    return file


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def items(root, meta):
    path = meta.get("entry_index")
    if path == "auto":
        for kind, (label, _) in KINDS.items():
            for file in sorted((root / kind).glob("*/" + label + ".json")):
                require(file.resolve().is_relative_to(root), f"Outside volume: {file}")
                require(re.fullmatch(r"[\w.-]+", file.parent.name, re.ASCII), f"Bad folder: {file}")
                yield kind, read(file), file.parent
        return
    if any(isinstance(meta.get(k), list) for k in KINDS):
        data = meta
    else:
        catalog = meta.get("catalog", "")
        file = path or (catalog if str(catalog).lower().endswith(".json") else "catalog.json")
        data = read(contained(root, root, file))
        if isinstance(data, list):
            data = {"entries": data}
    require(isinstance(data, dict) and any(k in data for k in KINDS), "Expected a record catalog")
    for kind in KINDS:
        records = data.get(kind, [])
        if kind == "entries" and type(records) is int and data is meta:
            continue
        require(isinstance(records, list), f"{kind} must be an array")
        for row in records:
            yield kind, row, root


def check(roots, metadata):
    records, links, contributions, seen = {}, [], set(), set()
    for n, raw in enumerate(roots):
        root = raw.resolve()
        meta = read(contained(root, root, metadata if n == 0 else "volume.json"))
        require(isinstance(meta, dict), "Expected a volume object")
        volume, number = meta.get("identifier"), meta.get("volume")
        require(type(number) is int and number > 0 and isinstance(volume, str) and
                re.fullmatch(r"[A-Z0-9]+-" + f"{number:02d}", volume), "Check volume ID and number")
        require(volume not in seen, f"Duplicate volume {volume}")
        seen.add(volume)
        for field in ("guide", "catalog"):
            if field in meta:
                contained(root, root, meta[field])
        count = 0
        for kind, row, parent in items(root, meta):
            require(isinstance(row, dict), f"Invalid record in {parent}")
            ident = row.get("global_id") or row.get("identifier") or row.get("id")
            code = key(ident)
            prefix = "PC-" + volume + "-" + KINDS[kind][1]
            require(ident.startswith(prefix) and re.fullmatch(r"\d{3,}", ident[len(prefix):], re.ASCII)
                    and int(ident[len(prefix):]) > 0, f"Check {kind} identifier {ident}")
            require(code not in records, f"Duplicate identifier {ident}")
            require(isinstance(row.get("title"), str) and row["title"].strip(), f"Missing title {ident}")
            require(not re.search(r"<[^<>]+>", json.dumps(row)), f"Possible placeholder in {ident}")
            records[code] = kind
            count += kind == "entries"
            for field in ("path", "article", "pdf", "tex", "code", "proof", "references_path"):
                if field in row:
                    value = row[field]
                    require(isinstance(value, str), f"Invalid {field} for {ident}")
                    start = root if value.split("/")[0] in KINDS else parent
                    contained(root, start, value)
            for field, target in LINKS.items():
                values = row.get(field, [])
                require(isinstance(values, list), f"{ident}: {field} must be a list")
                for value in values:
                    links.append((code, key(value), target))
            if "contributions" in row:
                require(kind == "articles" and isinstance(row["contributions"], list),
                        f"Bad contributions in {ident}")
                for c in row["contributions"]:
                    require(isinstance(c, dict) and all(isinstance(c.get(k), str) and c[k].strip()
                            for k in ("entry_id", "result", "location", "note")),
                            f"Incomplete contribution in {ident}")
                    target = key(c["entry_id"])
                    links.append((code, target, "entries"))
                    detail = (code, target, c["result"], c["location"], c["note"])
                    require(detail not in contributions, f"Repeated contribution {detail}")
                    contributions.add(detail)
        if type(meta.get("entries")) is int:
            require(meta["entries"] == count, f"Entry count discrepancy for {volume}")
    pairs = set()
    for source, target, kind in links:
        require(source != target and records.get(target) == kind,
                f"Unresolved, self or mistyped link {source} -> {target} ({kind})")
        if records[source] == "articles" and kind == "entries":
            pairs.add((source, target))
        if records[source] == "entries" and kind == "articles":
            pairs.add((target, source))
    coverage = {}
    for article, entry in pairs:
        coverage.setdefault(article, set()).add(entry)
    print(" / ".join(f"{list(records.values()).count(k)} {k}" for k in KINDS))
    print(f"{len(contributions)} contribution rows / {len(pairs)} article-entry pairs / "
          f"{sum(len(entries) >= 2 for entries in coverage.values())} joint articles")
    if not records:
        print("No active records. This is expected only for a blank starter.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("roots", type=Path, nargs="+", help="Local volume folders")
    parser.add_argument("--metadata", default="volume.json", help="Metadata filename for first root")
    args = parser.parse_args()
    try:
        check(args.roots, args.metadata)
    except (ValueError, OSError) as error:
        sys.exit(f"Check failed: {error}")
