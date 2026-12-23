"""Report installed commands. Never use kpsewhich to probe missing MiKTeX files."""
import os
import shutil
import subprocess
import sys
from pathlib import Path


def engine():
    path = shutil.which(os.environ.get("XELATEX", "xelatex"))
    if not path:
        raise SystemExit("XeLaTeX missing. See references/installation.md or set XELATEX.")
    # A version query uses no TeX input or package resolution.
    proc = subprocess.run([path, "--version"], capture_output=True, timeout=25)
    info = proc.stdout.decode(errors="replace")
    if proc.returncode or "xetex" not in info.lower():
        raise SystemExit("Cannot identify XeLaTeX. Check permissions and TeX setup.\n" +
                         proc.stderr.decode(errors="replace")[-600:])
    miktex = "miktex" in info.lower()
    if miktex:
        os.environ['MIKTEX_MPM_AUTOINSTALL'] = '0'
    return [path] + (["--disable-installer"] if miktex else [])


if __name__ == "__main__":
    print("Python", sys.version.split()[0])
    for tool in ("xelatex", "pdfinfo", "pdffonts", "pdftoppm", "bibtex", "biber", "code"):
        print(tool, shutil.which(tool) or "not on PATH")
    if os.name == "nt":
        for name in ("simsun.ttc", "simhei.ttf", "simkai.ttf", "simfang.ttf", "STXINGKA.TTF"):
            print(name, (Path(os.environ["WINDIR"]) / "Fonts" / name).is_file())
    print("Compiler:", engine())
    print("Run a test build to verify actual packages and fonts. No packages installed by this check.")
