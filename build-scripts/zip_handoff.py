"""Zips ../../Velomora-Handoff into ../../Velomora-Handoff-Package-v1.2.zip (top folder inside the zip: Velomora-Handoff/).
Leaves out: workspace/ (made by make_workspace.py), __pycache__, _shots, *.pyc, .tmp files.
python -X utf8 zip_handoff.py"""
import os, pathlib, zipfile

SK = pathlib.Path(__file__).resolve().parent.parent
SRC = SK.parent / "Velomora-Handoff"
OUT = SK.parent / "Velomora-Handoff-Package-v1.2.zip"
SKIP_DIRS = {"workspace", "__pycache__", "_shots"}
SKIP_EXT = {".pyc", ".tmp"}

if OUT.exists():
    OUT.unlink()
n = 0
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
    for root, dirs, files in os.walk(SRC):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in files:
            p = pathlib.Path(root) / f
            if p.suffix.lower() in SKIP_EXT:
                continue
            z.write(p, pathlib.Path("Velomora-Handoff") / p.relative_to(SRC))
            n += 1
print(n, "files ->", OUT, round(OUT.stat().st_size / 1e6, 1), "MB")
