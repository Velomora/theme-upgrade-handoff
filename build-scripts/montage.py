import sys, subprocess, os
from PIL import Image
paths=sys.argv[2:]; out=sys.argv[1]
args=[]
for i,p in enumerate(paths): args.append(f"m{i}={p}")
env=dict(os.environ,MSYS_NO_PATHCONV='1')
subprocess.run([sys.executable,'-I','-X','utf8','shoot.py',*args,'--top'],check=True,env=env,stdout=subprocess.DEVNULL)
ims=[Image.open(f'_shots/m{i}_d.jpg').resize((720,450)) for i in range(len(paths))]
cols=3; rows=(len(ims)+cols-1)//cols
sh=Image.new('RGB',(720*cols+10*(cols-1),450*rows+10*(rows-1)),'white')
for i,im in enumerate(ims): sh.paste(im,((i%cols)*730,(i//cols)*460))
sh.save(f'_shots/{out}.jpg',quality=75); print(sh.size)
