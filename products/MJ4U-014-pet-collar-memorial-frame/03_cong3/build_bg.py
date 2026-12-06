# Build MJ4U-014 print background (2740 px): wood + white photo border. Paw separate.
import numpy as np
from PIL import Image, ImageDraw
S=2740
w=Image.open('gen/wood_v1.png').convert('RGB').resize((S,S),Image.LANCZOS)
a=np.asarray(w).astype(np.float32)
target=np.array([129,102,82],np.float32)          # competitor face median (800 px scene)
med=np.median(a.reshape(-1,3),0)
a=np.clip(a*(target/med),0,255)
bg=Image.fromarray(a.astype(np.uint8))
d=ImageDraw.Draw(bg)
# white border: competitor 800px x135-391,y133-506, line ~2.5px -> print x=4.28x-308, y=4.28y-342
x0,x1=round(4.28*135-308),round(4.28*391-308); y0,y1=round(4.28*133-342),round(4.28*506-342)
d.rectangle([x0,y0,x1,y1],outline=(255,255,255),width=11)
bg.save('bg_2740.png'); print('median before',med.round(1),'border',x0,y0,x1,y1)
# paw: white, competitor x507-555,y342-385 -> print box
px0,px1=round(4.28*507-308),round(4.28*555-308); py0,py1=round(4.28*342-342),round(4.28*385-342)
W,H=px1-px0,py1-py0; k=4; P=Image.new('L',(W*k,H*k),0); g=ImageDraw.Draw(P)
def e(cx,cy,rx,ry): g.ellipse([(cx-rx)*W*k,(cy-ry)*H*k,(cx+rx)*W*k,(cy+ry)*H*k],fill=255)
e(0.50,0.70,0.27,0.24)                     # main pad
e(0.30,0.48,0.12,0.12); e(0.70,0.48,0.12,0.12)  # wait replaced below
P=Image.new('L',(W*k,H*k),0); g=ImageDraw.Draw(P)
e(0.50,0.72,0.26,0.25)
e(0.12,0.40,0.11,0.14); e(0.88,0.40,0.11,0.14)
e(0.33,0.16,0.11,0.15); e(0.67,0.16,0.11,0.15)
P=P.resize((W,H),Image.LANCZOS)
paw=Image.new('RGBA',(W,H),(255,255,255,0)); paw.putalpha(P); paw.save('paw.png')
print('paw box',px0,py0,px1,py1)
prev=bg.copy(); prev.paste(paw,(px0,py0),paw); prev.resize((900,900)).save('bg_preview.jpg')
