#!/usr/bin/env python3
"""Prepare one curated font from production/fonts/catalog.json (port of OpenMotion prepare-font.ts).

  prepare_font.py list [--lang en] [--role title]
  prepare_font.py show ID
  prepare_font.py ID [--weight 400] [--dest DIR]

Downloads the chosen face and its licence at the pinned upstream commit, verifies byte size
and SHA-256, caches under ~/.cache/reel-studio/fonts/<commit>/<id>/, and (with --dest) copies
font + licence side by side into the project (e.g. 03_project/src/media/fonts/). Prints JSON
including a ready @font-face block for raea (`staticFile` path). Never edits a composition.
Network: raw.githubusercontent.com (reachable from the cloud workspace).
"""
import argparse, hashlib, json, os, shutil, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
CATALOG = os.path.join(HERE, "..", "fonts", "catalog.json")


def load():
    return json.load(open(CATALOG))["fonts"]


def fetch(url, size, sha, path):
    if os.path.exists(path) and os.path.getsize(path) == size and hashlib.sha256(open(path, "rb").read()).hexdigest() == sha:
        return "cached"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data = urllib.request.urlopen(url, timeout=120).read()
    if len(data) != size or hashlib.sha256(data).hexdigest() != sha:
        sys.exit(f"verification failed for {url}: size {len(data)} (want {size})")
    open(path, "wb").write(data)
    return "downloaded"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("id")
    ap.add_argument("--weight")
    ap.add_argument("--dest")
    ap.add_argument("--lang")
    ap.add_argument("--role")
    a = ap.parse_args()
    fonts = load()
    if a.id == "list":
        rows = [f for f in fonts if (not a.lang or any(l.startswith(a.lang) for l in f["languages"])) and (not a.role or a.role in f["roles"])]
        print(json.dumps([{"id": f["id"], "family": f["family"], "category": f["category"], "roles": f["roles"],
                           "moods": f.get("moods"), "weights": sorted({x["weight"] for x in f["files"] if x["style"] == "normal"})} for f in rows], indent=1))
        return
    f = next((x for x in fonts if x["id"] == a.id), None)
    if not f:
        sys.exit(f"unknown font id {a.id}; run: prepare_font.py list")
    if a.id and not a.weight and len(sys.argv) > 2 and sys.argv[1] == "show":
        pass
    upright = [x for x in f["files"] if x["style"] == "normal"]
    if a.weight:
        pick = next((x for x in upright if x["weight"] == a.weight or ("-" in x["weight"] and int(x["weight"].split("-")[0]) <= int(a.weight) <= int(x["weight"].split("-")[1]))), None)
        if not pick:
            sys.exit(f"{f['family']} has no upright weight {a.weight}; available: {[x['weight'] for x in upright]}")
    else:
        pick = next((x for x in upright if x["weight"] in ("400",) or ("-" in x["weight"] and int(x["weight"].split("-")[0]) <= 400 <= int(x["weight"].split("-")[1]))), upright[0])
    cache = os.path.expanduser(f"~/.cache/reel-studio/fonts/{f['source']['commit']}/{f['id']}")
    fp = os.path.join(cache, pick["name"]); lp = os.path.join(cache, os.path.basename(f["license"]["url"]))
    s1 = fetch(pick["url"], pick["size"], pick["sha256"], fp)
    s2 = fetch(f["license"]["url"], f["license"]["size"], f["license"]["sha256"], lp)
    out = {"id": f["id"], "family": f["family"], "file": fp, "license": lp, "weight": pick["weight"], "status": [s1, s2],
           "limitations": f.get("limitations"), "pairings": f.get("pairings")}
    if a.dest:
        os.makedirs(a.dest, exist_ok=True)
        df = os.path.join(a.dest, pick["name"]); dl = os.path.join(a.dest, f"{f['id']}-{os.path.basename(lp)}")
        shutil.copyfile(fp, df); shutil.copyfile(lp, dl)
        rel = os.path.relpath(df, start=os.path.join(a.dest, "..")) if os.path.basename(a.dest) == "fonts" else os.path.basename(df)
        w = pick["weight"]
        out.update({"copied": df, "license_copied": dl,
                    "fontFace": "@font-face{font-family:'%s';src:url(${staticFile('%s')});font-weight:%s;font-style:normal;}" % (f["family"], rel, w.replace('-', ' '))})
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "show":
        f = next((x for x in load() if x["id"] == sys.argv[2]), None)
        print(json.dumps(f, indent=2, ensure_ascii=False)); sys.exit(0 if f else 1)
    main()
