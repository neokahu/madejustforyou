import sys
from PIL import Image, ImageFilter, ImageDraw
# paste a placed crop back, limited to a band (ymin..ymax in full-image px) inside the crop, 40 px feather
full,placed,out,x0,y0,x1,y1,ymin,ymax=sys.argv[1:]; x0,y0,x1,y1,ymin,ymax=map(int,(x0,y0,x1,y1,ymin,ymax))
F=Image.open(full).convert("RGB"); P=Image.open(placed).convert("RGB").resize((x1-x0,y1-y0),Image.LANCZOS)
m=Image.new("L",P.size,0)
ImageDraw.Draw(m).rectangle((40,max(40,ymin-y0),P.width-41,min(P.height-41,ymax-y0)),fill=255)
m=m.filter(ImageFilter.GaussianBlur(16)); F.paste(P,(x0,y0),m); F.save(out)
