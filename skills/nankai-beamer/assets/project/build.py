"""Build in the project root, then explicitly publish reviewed PDFs."""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
from datetime import datetime
from pathlib import Path

from check_environment import engine
from inspect_pdf import inspect

ROOT = Path(__file__).resolve().parent
ISSUE = re.compile(r"Missing character:|Overfull \\[hv]box|undefined (references|citations)|"
                   r"(Reference|Citation) .+ undefined|LaTeX Font Warning:|^! |"
                   r"Rerun to get|Label\(s\) may have changed|Please .?rerun", re.I | re.M)


def digest(path):
    return hashlib.sha256(path.read_bytes()).digest()


def publish(pdf, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.is_symlink():
        raise SystemExit("Unexpected output symlink")
    if target.exists():
        before = digest(target)
        if before == digest(pdf):
            print("Already current:", target)
            return
        old = ROOT / ".history" / datetime.now().strftime("%Y%m%d-%H%M%S-%f") / target.name
        old.parent.mkdir(parents=True, exist_ok=False)
        shutil.copy2(target, old)
        if digest(old) != before:
            raise SystemExit("Archive verification failed")
        print("Archived:", old)
    with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as tmp:
        stage = Path(tmp.name)
    try:
        shutil.copyfile(pdf, stage)
        if digest(stage) != digest(pdf):
            raise SystemExit("Copy verification failed")
        os.replace(stage, target)
        print("Exported:", target)
    finally:
        stage.unlink(missing_ok=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--entry", default="all")
    ap.add_argument("--render", action="store_true")
    ap.add_argument("--existing", action="store_true")
    ap.add_argument("--export", action="store_true")
    args = ap.parse_args()
    if args.existing and not args.export:
        ap.error("--existing requires --export")
    os.chdir(ROOT)
    cfg = json.loads(Path("project.json").read_text(encoding="utf-8-sig"))
    entries = cfg["entries"]
    if args.entry != "all" and args.entry not in entries:
        ap.error("choose " + ", ".join(entries))
    names = [v["output"].casefold() for v in entries.values()]
    if len(set(names)) != len(names):
        ap.error("duplicate output names")
    command = [] if args.existing else engine()
    pending = []
    for name, item in entries.items():
        if args.entry not in (name, "all"):
            continue
        dest = item["output"]
        if (not re.fullmatch(r"[\w-]+", name) or Path(dest).name != dest
                or not dest.lower().endswith(".pdf") or ":" in dest):
            ap.error("invalid entry or output name")
        out = Path("build") / name
        out.mkdir(parents=True, exist_ok=True)
        pdf = out / (name + ".pdf")
        log = pdf.with_suffix(".log")
        stamp = out / ".compiled"
        if not args.existing:
            stamp.unlink(missing_ok=True)
            for n in range(max(1, int(item.get("passes", 2))) + 2):
                proc = subprocess.run([*command, "-synctex=1", "-interaction=nonstopmode",
                                       "-halt-on-error", "-file-line-error",
                                       "-output-directory=" + out.as_posix(), name + ".tex"],
                                      stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
                if proc.returncode:
                    raise SystemExit(proc.stdout.decode(errors="replace")[-1900:])
                data = log.read_text(encoding="utf-8", errors="replace")
                if n + 1 >= item.get("passes", 2) and not re.search(
                        r"Rerun to get|Label\(s\) may have changed", data):
                    break
            if not pdf.is_file() or not pdf.with_suffix(".synctex.gz").is_file():
                raise SystemExit("Missing PDF or SyncTeX")
            print(name, n+1, "passes")
            stamp.write_bytes(digest(pdf))
        elif not stamp.exists() or digest(pdf) != stamp.read_bytes():
            raise SystemExit("Rebuild and review first. No matching successful build.")
        problems = [line for line in log.read_text(encoding="utf-8", errors="replace").splitlines()
                    if ISSUE.search(line)]
        for issue in problems:
            print("CHECK:", issue)
        if problems and args.export and not item.get("accept_warnings", False):
            raise SystemExit("Resolve warnings or set accept_warnings after review")
        if args.render or (shutil.which("pdfinfo") and shutil.which("pdffonts")):
            inspect(pdf, item.get("ratio"), args.render)
        else:
            print("Poppler unavailable. Review fonts and page dimensions separately.")
        pending.append((pdf, Path("output") / dest))
    if args.export:
        for pdf, target in pending:
            publish(pdf, target)


if __name__ == "__main__":
    main()
