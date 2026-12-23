"""Create a fresh project, or add one entry without replacing existing files."""
import argparse
import json
import os
import re
import shutil
from pathlib import Path
from check_environment import engine

HERE = Path(__file__).resolve().parents[1]
ASSETS = HERE / "assets"
RATIOS = {"43": 4/3, "169": 16/9, "1610": 1.6, "54": 1.25, "32": 1.5,
          "149": 14/9, "141": 1.41, "21": 2.0}


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("folder", type=Path)
    p.add_argument("--config", type=Path)
    p.add_argument("--entry")
    p.add_argument("--kind")
    p.add_argument("--fontset")
    p.add_argument("--aspect")
    p.add_argument("--theme-dir", type=Path)
    p.add_argument("--portable", action="store_true", help="use the alternative theme without the university logo")
    p.add_argument("--add", action="store_true")
    opt = p.parse_args()
    cfg = read(HERE / "defaults.json")
    if opt.config:
        cfg.update(read(opt.config))
    kind = opt.kind or cfg["kind"]
    choices = sorted(x.stem for x in (ASSETS / "templates").glob("*.tex"))
    if kind not in choices:
        p.error("choose " + ", ".join(choices))
    slides = kind == "slides"
    name = opt.entry or cfg.get("entry") or kind
    if name.casefold() == "all" or not re.fullmatch(r"[\w-]+", name):
        p.error("entry must be a simple file stem other than all")
    project = opt.folder.resolve()
    manifest = project / "project.json"
    if opt.add:
        plan = read(manifest)
    else:
        if project.exists() and any(project.iterdir()):
            p.error("use an empty directory or --add on an initialized project")
        plan = {"entries": {}}
    font = opt.fontset or cfg["fontset"]
    if font == "auto":
        font = "windows" if os.name == "nt" else "fandol"
        print("Chinese fontset:", font)
    aspect = str(opt.aspect or cfg.get("aspect", "43"))
    if not re.fullmatch("[a-zA-Z0-9_-]+", font) or (slides and aspect not in RATIOS):
        p.error("use a ctex fontset and a supported Beamer aspect code, e.g. 43 or 169")
    source = project / (name + ".tex")
    if name in plan["entries"] or source.exists():
        p.error("entry already exists")
    item = dict(output=cfg.get("output") or name + ".pdf", passes=int(cfg["passes"]))
    files = {}
    if slides:
        item["ratio"] = RATIOS[aspect]
        external = opt.theme_dir or os.getenv("NANKAI_THEME_DIR")
        if opt.portable:
            files["NankaiBeamer.sty"] = ASSETS / "portable.sty"
            print("Using alternative theme without a logo")
        else:
            theme = Path(external) if external else ASSETS / "nankai"
            files["NankaiBeamer.sty"] = theme / "NankaiBeamer.sty"
            logo = theme / "pic/Nankai_Logo.pdf"
            if not external or logo.is_file():
                files["pic/Nankai_Logo.pdf"] = logo
            print("Using custom theme:" if external else "Using bundled Nankai theme:", theme)
    if not opt.add:
        files.update({x.name: x for x in (ASSETS / "project").iterdir() if x.is_file()})
        files["check_environment.py"] = HERE / "scripts/check_environment.py"
        cmd = engine()
        settings = read(ASSETS / "settings.json")
        tool = settings["latex-workshop.latex.tools"][0]
        if os.environ.get("XELATEX"):
            tool["command"] = cmd[0]
        if len(cmd) > 1:
            tool['env'] = {'MIKTEX_MPM_AUTOINSTALL': '0'}
        tool["args"] = cmd[1:] + tool["args"]
        settings["latex-workshop.latex.recipes"][0]["tools"] = [tool["name"]] * max(1, item["passes"])
    for rel, src in files.items():
        dst = project / rel
        if not src.is_file() or (dst.exists() and dst.read_bytes() != src.read_bytes()):
            p.error("missing or conflicting resource: " + rel)
    tex = (ASSETS / "templates" / (kind + ".tex")).read_text(encoding="utf-8")
    sans, closing = "", ""
    if font == "windows":
        sans = r"\setCJKsansfont{KaiTi}" if slides else r"\setCJKsansfont{SimHei}"
        if slides and (Path(os.getenv("WINDIR", ".")) / "Fonts/STXINGKA.TTF").is_file():
            closing = r"\setCJKfamilyfont{closing}{STXingkai}\renewcommand{\closingface}{\CJKfamily{closing}}"
    tex = tex.replace("@@sans@@", sans).replace("@@closing@@", closing)
    for key, val in dict(fontset=font, aspect=aspect, size=cfg["size"],
                          paper=cfg.get("paper", "a4paper"), margin=cfg.get("margin", "25mm")).items():
        tex = tex.replace("@@" + key + "@@", str(val))
    (project / "build" / name).mkdir(parents=True, exist_ok=True)
    for rel, src in files.items():
        dst = project / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        if not dst.exists():
            shutil.copyfile(src, dst)
    if not opt.add:
        (project / ".vscode").mkdir()
        write(project / ".vscode/settings.json", settings)
    source.write_text(tex, encoding="utf-8")
    plan["entries"][name] = item
    write(manifest, plan)
    with (project / "README.md").open("a", encoding="utf-8") as readme:
        readme.write(f"\n- {name}.tex → build/{name}/{name}.pdf → output/{item['output']}\n")
    print("Created", source)


if __name__ == "__main__":
    main()
