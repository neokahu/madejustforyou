# Flat draft of the MJ4U-014 print file (for owner look-check only; the real file is built by Teeinblue).
import sys
from PIL import Image, ImageDraw, ImageFont
S=2740
bg=Image.open('03_cong3/bg_2740.png').convert('RGBA')
paw=Image.open('03_cong3/paw.png'); bg.alpha_composite(paw,(1862,1122))
# sample photo: dog from competitor default mockup (draft only)
m=Image.open('clipart-goc/anh-mau/AH590-HAL1990-Mockup-Default.jpg').convert('RGB')
ph=m.crop((290,333,728,1012))                       # photo area inside its white border
x0,y0,x1,y1=327,265,1309,1794; W,H=x1-x0,y1-y0
r=max(W/ph.width,H/ph.height); ph=ph.resize((round(ph.width*r),round(ph.height*r)),Image.LANCZOS)
ph=ph.crop(((ph.width-W)//2,(ph.height-H)//2,(ph.width-W)//2+W,(ph.height-H)//2+H)); bg.paste(ph,(x0,y0))
q=Image.open('clipart-goc/buildyou/cliparts_8f91b516-a462-4f20-9613-c7bf6957bae5.png').convert('RGBA').resize((1191,1191),Image.LANCZOS)
bg.alpha_composite(q,(1373,77))
d=ImageDraw.Draw(bg)
sp=ImageFont.truetype('00_cong0/fonts/SpectralSC-Medium.ttf',188)
sc=ImageFont.truetype('/System/Library/Fonts/Supplemental/SnellRoundhand.ttc',120)
d.text((1955,1438),'CHARLIE',font=sp,fill='white',anchor='mm')
d.text((1971,1597),'in loving memory',font=sc,fill='white',anchor='mm')
d.text((1928,1764),'2020',font=sp,fill='white',anchor='mm')
dr=bg.copy(); g=ImageDraw.Draw(dr)
# overlay: safe area + both slots (1.3 in red, 2 in yellow) for checking
g.rectangle([182,182,2558,2558],outline=(0,255,255,255),width=4)
for (a,b,c,e),col in [((283,1972,436,2338),(255,0,0,255)),((284,1879,460,2468),(255,255,0,255))]:
    g.rectangle([a,b,c,e],outline=col,width=6); g.rectangle([S-c,b,S-a,e],outline=col,width=6)
bg.convert('RGB').save('03_cong3/draft_print.png')
dr.convert('RGB').resize((1370,1370),Image.LANCZOS).save('03_cong3/draft_print_overlay.jpg',quality=90)
print('ok')
