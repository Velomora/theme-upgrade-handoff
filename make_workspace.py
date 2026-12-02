"""Builds `workspace/` so the test and build scripts run unchanged.

The scripts in build-scripts/ were written inside the original project, where the scripts folder was called `_build`
and sat next to a folder called `site`, with `_build/gen` holding the image scripts. They also open http://localhost:4361.
This script recreates that layout without copying the big folders:

    workspace/_build        small real copy of build-scripts/ (the scripts)
    workspace/_build/raw    -> link to build-scripts/raw   (232 saved live pages)
    workspace/_build/gen    -> link to image-generation/
    workspace/site          -> link to preview-site/

(links are folder junctions on Windows, symlinks on Mac / Linux; a plain copy is the last resort)

    python make_workspace.py
    python serve_preview.py 4361            (leave running in one terminal)
    cd workspace/_build
    python -X utf8 pdp_sweep.py             (see docs/08-QA-AND-TESTING.md)

Warning: build.py writes into workspace/site, which is preview-site. Back it up before you rebuild.
"""
import os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.join(HERE, "workspace")
BS = os.path.join(HERE, "build-scripts")


def link(target, dest):
    if os.path.lexists(dest):
        return "exists"
    if os.name == "nt":
        r = subprocess.run(["cmd", "/c", "mklink", "/J", dest, target], capture_output=True, text=True)
        if r.returncode == 0:
            return "junction"
    else:
        try:
            os.symlink(target, dest, target_is_directory=True)
            return "symlink"
        except OSError:
            pass
    shutil.copytree(target, dest)
    return "copy"


if __name__ == "__main__":
    for need in ("build-scripts", "preview-site", "image-generation"):
        if not os.path.isdir(os.path.join(HERE, need)):
            sys.exit(f"missing folder: {need} (unzip the whole package first)")
    os.makedirs(WS, exist_ok=True)
    b = os.path.join(WS, "_build")
    if not os.path.isdir(b):
        shutil.copytree(BS, b, ignore=shutil.ignore_patterns("raw", "__pycache__"))
        print("workspace/_build: copied the scripts")
    else:
        print("workspace/_build: exists")
    print("workspace/_build/raw:", link(os.path.join(BS, "raw"), os.path.join(b, "raw")))
    print("workspace/_build/gen:", link(os.path.join(HERE, "image-generation"), os.path.join(b, "gen")))
    print("workspace/site:", link(os.path.join(HERE, "preview-site"), os.path.join(WS, "site")))
    print("done. Next: python serve_preview.py 4361   then   cd workspace/_build")
