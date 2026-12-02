import sys
from PIL import Image
name=sys.argv[1]; step=int(sys.argv[2]) if len(sys.argv)>2 else 1900; maxn=int(sys.argv[3]) if len(sys.argv)>3 else 4
im=Image.open(f'_shots/{name}.jpg'); W,H=im.size
n=min(maxn,(H+step-1)//step)
sheet=Image.new('RGB',(W*n+10*(n-1),step),'white')
for i in range(n):
    sheet.paste(im.crop((0,i*step,W,min(H,(i+1)*step))),(i*(W+10),0))
sheet.save(f'_shots/{name}_sheet.jpg',quality=72); print(sheet.size,H)
