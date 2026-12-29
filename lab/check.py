"""Offline checks for a full checkout. These checks do not certify the proofs."""
import argparse
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
# Preserve the mathematical text of reviewed versions. New arguments need
# a new revision and review scope, never a silently inherited verdict.
SNAPSHOTS = {
    "982-I": ("ec6afbe", "erdos/982/README.md", "## Statement", "## Scope,"),
    "982-II": ("7d60813", "erdos/982/Stability.md", "Keep precisely", "The reviewer's"),
    "982-III": ("998059c", "erdos/982/Asymptotic.md", "Let $n", "## Scope"),
    "1120-I": ("9ebdf11", "erdos/1120/README.md", "Let $f", "This refines"),
}


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def run(*args, cwd=ROOT):
    p = subprocess.run(args, cwd=cwd, text=True, encoding="utf-8",
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    require(p.returncode == 0, f"{args} failed\n{p.stdout}")
    return p.stdout


def body(key, text, start, end):
    section = text[text.index(start):text.index(end)]
    if key == "1120-I":
        section = section.replace("**Proposed theorem.**", "**Theorem.**")
        proof = text[text.index("## Proof"):]
        section += proof.split("\nThe [second calculation]")[0].split("\n**Disclosure.")[0]
    return section.strip()


def records():
    register = read("README.md")
    log = read("RESEARCH.md")
    for doc in ROOT.rglob("*.md"):
        if ".git" in doc.parts:
            continue
        for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
            if link.startswith(("https://", "http://", "#")):
                continue
            path = (doc.parent / link.split("#")[0]).resolve()
            require(path.is_relative_to(ROOT) and path.exists(), f"{doc.name}: {link}")
    for key, (rev, path, start, end) in SNAPSHOTS.items():
        rows = [s for s in register.splitlines() if s.startswith(f"| [{key}](")]
        sha = run("git", "rev-parse", "--verify", rev+"^{commit}").strip()
        require(len(rows) == 1 and f"]({path})" in rows[0] and
                f"/blob/{sha}/{path})" in rows[0], f"{key}: check revision link")
        old = run("git", "show", f"{sha}:{path}")
        require(body(key, old, start, end) == body(key, read(path), start, end),
                f"{key}: proof changed, separate the new version from previous evidence")
    tasks = set()
    ready = 0
    for line in read("STATE.md").splitlines():
        if not line.startswith("| ") or line.startswith(("| ID ", "| ---")):
            continue
        task, state, target, question = [v.strip() for v in line.strip("|").split("|")]
        require(re.fullmatch(r"[A-Z]+\d+", task) and task not in tasks and
                not re.search(rf"^## .+ · {task} ·", log, re.M),
                f"Duplicate, closed or invalid task {task}")
        require(state in {"READY", "WAIT", "HOLD"} and question and
                (target == "portfolio" or f"[{target}](" in register),
                f"Invalid task {task}")
        tasks.add(task)
        ready += state == "READY"
    require(ready == 1 or (ready == 0 and "Paused because" in read("STATE.md")),
            "Keep one READY task or explain the pause with 'Paused because'")
    print("Local links, reviewed texts and queue passed")


def lean():
    here = ROOT / "erdos/982"
    version = (here / "lean-toolchain").read_text().strip().split(":v")[-1]
    banner = run("lean", "--version", cwd=here)
    require(f"version {version}," in banner, banner)
    print(banner.strip())
    report = run("lean", "-DwarningAsError=true", "Counts.lean", cwd=here)
    for name in ("squares", "trim", "large", "small"):
        match = re.search(rf"^'E982\.{name}' depends on axioms: \[([^\]]*)\]$", report, re.M)
        require(match and set(match[1].split(", ")) <= {"propext", "Quot.sound"},
                f"Inspect the dependencies of {name}\n{report}")
    print(report.strip())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lean", action="store_true", help="require the pinned Lean and Std")
    args = parser.parse_args()
    require(sys.version_info >= (3, 10) and __debug__, "Use Python 3.10+ without -O")
    records()
    for path in ("982/check.py", "982/stability.py", "982/asymptotic.py",
                 "982/indices.py", "1120/crosscheck.py", "1120/prior.py"):
        script = ROOT / "erdos" / path
        print(path, run(sys.executable, "-I", "-B", script.name, cwd=script.parent).strip())
    if args.lean:
        lean()
    else:
        print("SKIPPED Lean. Use --lean to require it.")


if __name__ == "__main__":
    main()
