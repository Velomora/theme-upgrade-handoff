import subprocess, sys, pathlib, shutil, glob
H = pathlib.Path(__file__).parent
SRC = {"uplift":"tile_uplift_0.png","tape":"tile_tape_0.png","shape":"tile_shape_0.png","covers":"tile_covers3_0.png"}
def run(n):
    keep=H/"out"/f"_orig_tile_{n}.png"
    if not keep.exists(): shutil.copy(H/"out"/SRC[n],keep)
    return subprocess.Popen([sys.executable,"-I","-X","utf8",str(H/"gemini.py"),f"tilelight_{n}",str(H/"bg_prompt.txt"),"--ref",str(keep),"--ratio","4:5"],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
todo=list(SRC)
for attempt in range(4):
    procs=[(n,run(n)) for n in todo if not glob.glob(str(H/"out"/f"tilelight_{n}_*.png"))]
    if not procs: break
    for n,p in procs:
        out,_=p.communicate(timeout=520); print(attempt,n,"->",out.strip()[:40])
print({n:bool(glob.glob(str(H/"out"/f"tilelight_{n}_*.png"))) for n in SRC})
