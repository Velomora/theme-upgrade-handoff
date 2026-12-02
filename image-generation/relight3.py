import subprocess, sys, pathlib, shutil
H = pathlib.Path(__file__).parent
procs=[]
for n in ("bunny","covers","tape"):
    src=H/"out"/f"card_{n}_0.png"; keep=H/"out"/f"_orig_card_{n}.png"
    shutil.copy(src,keep)
    procs.append((n,subprocess.Popen([sys.executable,"-I","-X","utf8",str(H/"gemini.py"),f"cardlight2_{n}",str(H/"bg_prompt.txt"),"--ref",str(keep),"--ratio","2:3"],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)))
for n,p in procs:
    out,_=p.communicate(timeout=520); print(n,"->",out.strip()[-100:])
