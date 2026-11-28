#!/usr/bin/env python3
"""Provenance census of a generated build.

Counts the provenance tags [a], [b], [c] in the source files of a build and
classifies the [a] tags by what they cite (model element, annex entry,
requirement, contract text, legacy code, or nothing).

Usage:
    python provenance_census.py <build_folder> [--out census.md] [--include tests]

By default the census counts the application code only (the folder
`flightsim/` under <build_folder>, or the whole folder if there is no
`flightsim/`). With `--include tests` the `tests/` folder is counted as well,
in a separate block, so both readings of Table 2 are available.

A tag is counted once per occurrence. The text following the tag on the same
line (up to the next tag or end of line) is used to classify an [a] tag:

    annex        Dn, Bn, "Behaviour n", "Decision n", "Annex"
    model        a .sysml file name, a TA/model element (part, port, item,
                 attribute, action, state, requirement def names in CamelCase
                 with a known prefix), or the words "model", "TA", "LA"
    requirement  L2SYS-REQ-..., nn.nn style requirement ids, "REQ"
    contract     Section/Sec./R-n (procedure prompt)/Conventions/"contract"
    legacy       "legacy", a legacy file name (.py) cited as source
    uncited      nothing recognisable after the tag

Adjust the regular expressions in CLASSES to the citation style of the build
if the classification report shows many entries under `uncited`.
"""
import argparse
import os
import re
import sys
from collections import Counter, defaultdict

# A tag is "[a]", "[b]", "[c]", or the letter followed by a citation inside
# the same bracket: "[a: fsim_TA_System.sysml]", "[a B3]", "[a-L2SYS-REQ-01.08]".
TAG_RE = re.compile(r"\[(a|b|c)(?=[\]\s:;,\-/|])([^\]]*)\]")

# Order matters: first matching class wins.
CLASSES = [
    ("annex", re.compile(r"\b(D|B)\d{1,2}\b|\bBehaviou?r\s*\d|\bDecision\s*\d|\bAnnex\b", re.I)),
    ("requirement", re.compile(r"L2SYS[-_ ]?REQ|\bREQ[-_ ]?\d|\b\d{2}\.\d{2}[a-z]?\b", re.I)),
    ("model", re.compile(r"\.sysml\b|\bfsim_\w+|\b(TA|LA|RVM|R2F)\b|\bmodel\b|\b(part|port|item|attribute|action|state|interface)\s+\w+", re.I)),
    ("contract", re.compile(r"\bSec(tion|\.)\s*\d|\bR-\d{1,2}\b|\bConvention|\bcontract\b|\bacceptance criteri", re.I)),
    ("legacy", re.compile(r"\blegacy\b|\w+_standalone\.py|\breference (build|code)\b", re.I)),
]

SKIP_DIRS = {".git", ".venv", "venv", ".venv311", ".venv314", "__pycache__",
             ".pytest_cache", "node_modules", "tiles", "tile_cache", "snapshots"}
EXTS = {".py", ".md", ".txt", ".bat", ".json", ".toml", ".cfg", ".ini"}


def iter_files(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS
                       and "venv" not in d.lower() and "site-packages" not in d.lower()]
        for fn in filenames:
            if os.path.splitext(fn)[1].lower() in EXTS:
                yield os.path.join(dirpath, fn)


def classify(text):
    for name, rx in CLASSES:
        if rx.search(text):
            return name
    return "uncited"


def census(root):
    """Return per-file tag counts, per-file [a] classes, and examples."""
    per_file = {}
    examples = defaultdict(list)
    for path in sorted(iter_files(root)):
        try:
            with open(path, encoding="utf-8", errors="replace") as fh:
                lines = fh.readlines()
        except OSError:
            continue
        tags = Counter()
        classes = Counter()
        for ln, line in enumerate(lines, 1):
            matches = list(TAG_RE.finditer(line))
            for i, m in enumerate(matches):
                tag = m.group(1)
                tags[tag] += 1
                if tag == "a":
                    end = matches[i + 1].start() if i + 1 < len(matches) else len(line)
                    cited = (m.group(2) + " " + line[m.end():end]).strip()
                    cls = classify(cited)
                    classes[cls] += 1
                    if len(examples[cls]) < 5:
                        examples[cls].append(f"{os.path.relpath(path, root)}:{ln}: {line.strip()[:110]}")
        if tags:
            per_file[os.path.relpath(path, root)] = (tags, classes)
    return per_file, examples


def loc(root):
    n = 0
    for path in iter_files(root):
        if path.endswith(".py"):
            with open(path, encoding="utf-8", errors="replace") as fh:
                n += sum(1 for l in fh if l.strip())
    return n


def report(title, root, out):
    per_file, examples = census(root)
    tot = Counter()
    cls = Counter()
    for tags, classes in per_file.values():
        tot.update(tags)
        cls.update(classes)
    n = sum(tot.values())
    out.append(f"## {title}  (`{root}`)\n")
    out.append(f"Non-blank Python lines: {loc(root)}\n")
    out.append("| File | [a] | [b] | [c] | total |")
    out.append("|---|---:|---:|---:|---:|")
    for f, (tags, _) in per_file.items():
        out.append(f"| `{f}` | {tags['a']} | {tags['b']} | {tags['c']} | {sum(tags.values())} |")
    out.append(f"| **Total** | **{tot['a']}** | **{tot['b']}** | **{tot['c']}** | **{n}** |")
    if n:
        out.append(f"\nShares: [a] {100*tot['a']/n:.0f} %, [b] {100*tot['b']/n:.0f} %, [c] {100*tot['c']/n:.0f} %\n")
    out.append("### What the [a] tags cite\n")
    out.append("| Class | Count | Share of [a] |")
    out.append("|---|---:|---:|")
    for name in ["model", "annex", "requirement", "contract", "legacy", "uncited"]:
        c = cls[name]
        share = f"{100*c/tot['a']:.0f} %" if tot['a'] else "-"
        out.append(f"| {name} | {c} | {share} |")
    out.append("\nExamples per class (first five):\n")
    for name in ["model", "annex", "requirement", "contract", "legacy", "uncited"]:
        for ex in examples.get(name, []):
            out.append(f"- {name}: `{ex}`")
    out.append("")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("build")
    ap.add_argument("--out", default=None, help="write the markdown report here")
    ap.add_argument("--include", nargs="*", default=[], help="extra sub-folders to count separately, e.g. tests")
    ap.add_argument("--show-forms", action="store_true", help="list the distinct bracket forms [a…], [b…], [c…] found, with counts")
    args = ap.parse_args()

    app = os.path.join(args.build, "flightsim")
    if not os.path.isdir(app):
        app = args.build
    roots = [app] + [os.path.join(args.build, s) for s in args.include]

    if args.show_forms:
        forms = Counter()
        rx = re.compile(r"\[[abc][^\]]{0,60}\]")
        for path in (f for r in roots if os.path.isdir(r) for f in iter_files(r)):
            with open(path, encoding="utf-8", errors="replace") as fh:
                for line in fh:
                    for m in rx.finditer(line):
                        f = m.group(0)
                        # collapse the citation to its first token so forms group
                        head = re.match(r"\[[abc][\s:;,\-/|]*\S{0,12}", f).group(0)
                        forms[head] += 1
        for f, c in forms.most_common(40):
            print(f"{c:5d}  {f}")
        return

    out = ["# Provenance census\n"]
    report("Application code", app, out)
    for sub in args.include:
        p = os.path.join(args.build, sub)
        if os.path.isdir(p):
            report(sub, p, out)
        else:
            out.append(f"(folder `{p}` not found)\n")
    text = "\n".join(out)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(text)
        print(f"written {args.out}")
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
