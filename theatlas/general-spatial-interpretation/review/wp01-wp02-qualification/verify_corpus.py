#!/usr/bin/env python3
"""Verify the pinned corpus from an extracted repository; optionally build a compact review ZIP."""
import argparse, hashlib, json, pathlib, zipfile
from pathlib import Path
BASE = Path("theatlas/general-spatial-interpretation/review/wp01-wp02-qualification")
def blob(b):
    return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("repository",type=Path,help="Extracted pinned repository root")
    ap.add_argument("--zip",type=Path,help="New compact reviewer archive; existing file is refused")
    a=ap.parse_args(); root=a.repository.resolve(strict=True)
    manifest_path=root/BASE/"corpus_manifest.json"
    m=json.loads(manifest_path.read_bytes()); seen=set(); verified=[]
    for row in m["files"]:
        rel=Path(row["path"])
        if rel.is_absolute() or ".." in rel.parts or row["path"] in seen: raise SystemExit("invalid inventory path")
        seen.add(row["path"]); p=root/rel
        if p.is_symlink() or p.resolve()!=p or not p.is_file(): raise SystemExit("missing or aliased: "+str(rel))
        b=p.read_bytes()
        if len(b)!=row["bytes"] or blob(b)!=row["git_blob"]: raise SystemExit("blob mismatch: "+str(rel))
        if "sha256" in row and hashlib.sha256(b).hexdigest()!=row["sha256"]: raise SystemExit("evidence SHA-256 mismatch: "+str(rel))
        verified.append((row["path"],b))
    if len(verified)!=m["original_source_files"]+m["raw_evidence_files"]: raise SystemExit("inventory count mismatch")
    print("PASS:",len(verified),"pinned corpus files;",m["raw_evidence_files"],"raw evidence SHA-256 checks")
    if a.zip:
        with zipfile.ZipFile(a.zip,"x",compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
            for p,b in verified:z.writestr(p,b)
            for name in ("corpus_manifest.json","README.md","verify_corpus.py"):
                p=BASE/name;z.writestr(p.as_posix(),(root/p).read_bytes())
        print("Created",a.zip)
if __name__=="__main__": main()
