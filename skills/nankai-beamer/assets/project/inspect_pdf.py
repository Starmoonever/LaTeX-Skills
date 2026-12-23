"""Inspect a PDF using Poppler. Rendering is separate from visual approval."""
import argparse
import os
import re
import shutil
import subprocess
from pathlib import Path


def poppler(tool, *args):
    exe = shutil.which(tool)
    if not exe:
        raise SystemExit(f"Missing {tool}. Install Poppler or use a separate PDF viewer.")
    proc = subprocess.run([exe, *map(str, args)], capture_output=True,
                          env=dict(os.environ, LC_ALL="C"))
    if proc.returncode:
        raise SystemExit(proc.stderr.decode(errors="replace")[-600:])
    return proc.stdout.decode(errors="replace")


def inspect(pdf, ratio=None, render=False):
    pdf = Path(pdf).resolve()
    count = int(re.search(r"(?m)^Pages:\s+(\d+)", poppler("pdfinfo", pdf))[1])
    data = poppler("pdfinfo", "-f", 1, "-l", count, pdf)
    sizes = re.findall(r"size:\s+([\d.]+) x ([\d.]+) pts", data)
    if len(sizes) != count:
        raise SystemExit("Could not read page dimensions")
    print(pdf.name, count, "pages,", sorted(set(sizes)), "pt")
    if ratio and any(abs(float(w)/float(h)-ratio) > 0.002 for w, h in sizes):
        raise SystemExit("Page ratio mismatch")
    fonts = poppler("pdffonts", pdf).splitlines()
    print("Fonts:", ", ".join(row.split()[0] for row in fonts[2:] if row.strip()))
    if any(re.search(r"\bno\s+(yes|no)\s+(yes|no)\s+\d+\s+\d+\s*$", row) for row in fonts[2:]):
        raise SystemExit("Unembedded fonts found")
    if render:
        path = pdf.parent / "review" / pdf.stem
        path.mkdir(parents=True, exist_ok=True)
        poppler("pdftoppm", "-png", "-scale-to", 1280, pdf, path / "page")
        print("Review pages 1 through", count, "in", path)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf", type=Path)
    ap.add_argument("--ratio", type=float, help="width divided by height")
    ap.add_argument("--render", action="store_true")
    args = ap.parse_args()
    inspect(args.pdf, args.ratio, args.render)
