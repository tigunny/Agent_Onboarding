"""Create private onboarding drafts and report the first outstanding human check."""
import argparse
from datetime import date
import json
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parent
CHECKS = [
    ("01-request.md", "01 Request", ["Owner confirmed"]),
    ("02-interview.md", "02 Gate A", ["Gate A sign-off (owner)", "Gate A sign-off (security reviewer)"]),
    ("03-identity.md", "03 Identity", ["Identity reviewer", "Dedicated, owned, no reused login"]),
    ("04-access-review.md", "04 Gate B", ["Data owner approval"]),
    ("05-approval-policy.md", "05 Policy", ["Owner sign-off"]),
    ("06-audit-and-offboarding.md", "06 Gate C", ["Logging and kill switch tested"]),
]

def location(slug):
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug) or len(slug)>64:
        raise ValueError("Use a short lowercase slug with optional internal hyphens.")
    root = ROOT / "runs"
    dest = root / slug
    if root.is_symlink() or dest.is_symlink() or dest.resolve().parent != root.resolve():
        raise ValueError("Use a direct run directory.")
    return dest

def new(slug):
    path = location(slug)
    shutil.copytree(ROOT / "_templates" / "agent-run", path)
    return path

def signed(text, field):
    match = re.search(r"^- " + re.escape(field) + r":[ \t]*([^,\n]+), (\d{4}-\d\d-\d\d)[ \t]*$", text, re.M)
    if not match or match[1].strip().lower() in {"", "pending", "name", "no", "denied", "tbd", "n/a"}:
        return False
    try:
        date.fromisoformat(match[2])
    except ValueError:
        return False
    return True

def status(slug):
    path = location(slug)
    if not path.is_dir():
        raise ValueError("Unknown run")
    for name,stage,fields in CHECKS:
        files = [name]
        if name.startswith("04"): files.append("04-access-grants.sql")
        if name.startswith("06"): files.append("audit-log.sample.jsonl")
        for file in files:
            item = path/file
            if not item.is_file() or item.is_symlink():
                return stage+" | Missing local file "+file
            data = item.read_text(encoding="utf-8-sig")
            if not data.strip() or "[fill]" in data.lower():
                return stage+" | Complete "+file
            if file==name:
                text=data
            if file.startswith("02"):
                answers = {}
                for line in data.splitlines():
                    cells = [s.strip() for s in line.split("|")]
                    if len(cells)>=5 and cells[1].isdigit():
                        answers[int(cells[1])] = cells[3].lower().strip(" .?!")
                for n in range(1,15):
                    if answers.get(n,"") in {"","not sure","unknown","tbd","pending"}:
                        return stage+f" | Resolve question {n}"
            if file.endswith(".jsonl"):
                previous="GENESIS"
                for line in data.splitlines():
                    record=json.loads(line)
                    if not isinstance(record,dict) or not all(record.get(k) for k in ("time","agent","owner","action","target","result","hash")) or record.get("prev_hash")!=previous:
                        return stage+" | Check sample log fields and links"
                    previous=record["hash"]
        if name.startswith("03"):
            if not any(signed(text,f) for f in fields):
                return stage+" | Awaiting identity review"
        else:
            for f in fields:
                if not signed(text,f):
                    return stage+" | Awaiting "+f
    return "All checklist entries present | Human release review required"

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command",choices=["new","status"])
    parser.add_argument("slug")
    args=parser.parse_args()
    try:
        if args.command=="new": new(args.slug)
        print(status(args.slug))
    except (ValueError,OSError) as exc:
        parser.error(str(exc))
