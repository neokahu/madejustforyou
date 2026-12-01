from PIL import ImageFont
F=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',76)
OUT=20; SAFE=950
# (script, id, arms, on, off, text)
C=[
('K01','H-A','A',0.20,3.20,"Maple's bowl still sits / in the sun."),
('K01','H-B','B',0.20,3.20,"Mom held it up / in Maple's sun."),
('K01','C1','AB',3.20,6.80,"Their boy Sam still walks / around Maple's spot."),
('K01','C2','AB',6.80,10.20,"So they hung a / suncatcher right above it."),
('K01','C3','AB',10.20,13.40,"Mom chose the breed / and added Maple's name."),
('K01','C4','AB',13.90,17.20,"Next morning, Sam sat / where Maple slept."),
('K01','C5','AB',18.00,21.60,"Mom sat down beside / him in Maple's sun."),
('K03','A1','A',0.20,2.50,"Mom and Dad's / new window"),
('K03','A2','A',2.50,4.60,"holds every / family dog."),
('K03','B1','B',0.20,4.60,"She's holding every / dog they ever had."),
('K03','C3','AB',4.60,7.90,"All four dogs they lost / grew up there."),
('K03','C4','AB',7.90,10.80,"Their kids picked / each breed and name:"),
('K03','C5','AB',10.80,14.00,"Lady, Buster, / Rosie and Finn."),
('K03','C6','AB',14.00,17.30,"Dad hung it in / the new window first,"),
('K03','C7','AB',17.30,19.80,"before a single box / was unpacked."),
('K06','A1','A',0.20,3.05,"He noticed Mom never / took Bear's collar"),
('K06','A2','A',3.05,4.60,"off its hook."),
('K06','B1','B',0.20,4.60,"Mom always kept Bear's / collar on its hook."),
('K06','3','AB',4.60,7.90,"Her son picked Bear's / breed from over 100,"),
('K06','4','AB',7.90,10.40,"and added Bear's / name for Mom."),
('K06','5a','AB',10.40,13.20,"Mom finally took / the collar down,"),
('K06','5b','AB',13.20,16.20,"and held it up / to Bear's suncatcher."),
('K06','5c','AB',16.20,19.60,"They hung Bear's / suncatcher by the collar."),
('K09','H-A','A',0.20,3.00,"Grandpa knew those ears / right away."),
('K09','H-B','B',0.20,3.00,"They pooled their / allowance for Grandpa."),
('K09','C1','AB',3.00,5.90,"He'd gone quiet since / his Boxer died."),
('K09','C2','AB',5.90,10.20,"So his grandkids chose / a Boxer suncatcher"),
('K09','C3','AB',10.20,12.10,"and added / Duke's name."),
('K09','C4','AB',12.10,15.00,"He read it / and laughed out loud."),
('K09','C5','AB',16.20,19.60,"His granddaughter / hung it in his window,"),
('K09','C6','AB',19.60,22.50,"and Grandpa pulled both / kids close."),
('K11','H-A','A',0.00,3.20,"Only one Daisy ever / slept on this windowsill."),
('K11','H-B','B',0.00,3.20,"Daisy's spot caught the / sun again this morning."),
('K11','C1','AB',3.70,7.70,"Ruth and her husband / kept Daisy's cushion."),
('K11','C2','AB',8.30,11.40,"The sun came through / Daisy's suncatcher."),
('K11','C3','AB',12.00,15.50,"They had chosen Daisy's / breed and name."),
('K11','C4','AB',16.20,18.70,"Her husband stood / beside her,"),
('K11','C5','AB',18.70,22.00,"and now they share / Daisy's sunny spot."),
('K21','A1','A',0.00,2.81,"His neighbor still / watches the empty porch."),
('K21','A2','A',2.81,5.00,"He hopes / she'll smile today."),
('K21','B1','B',0.10,2.40,"He knew her / Beagle's name"),
('K21','B2','B',2.40,5.00,"long before he / learned hers."),
('K21','K1','AB',5.00,8.00,"Bailey's bowl was still / by her door."),
('K21','K2','AB',8.00,10.20,"She knew / Bailey at once."),
('K21','K3','AB',10.20,13.40,"He'd chosen her Beagle / and added Bailey's name."),
('K21','K4','AB',13.40,15.70,"Bailey greeted him / every morning."),
('K21','K5','AB',16.20,19.10,"They hung it together / in her window."),
('K21','K6','AB',19.10,22.20,"That morning, she smiled / at him again."),
]
fails=0; tot={}; prev={}
for s,i,arms,on,off,t in C:
    lines=[l.strip() for l in t.split(' / ')]
    flat=' '.join(lines); w=len(flat.split()); ch=len(flat); d=round(off-on,2)
    wps=w/d; cps=ch/d; mn=max(1.5,0.5+0.33*w)
    px=[round(F.getlength(l))+OUT for l in lines]
    bad=[]
    if wps>2.5+1e-9: bad.append('w/s')
    if cps>17: bad.append('cps')
    if d+1e-9<mn: bad.append('min')
    if w>8: bad.append('words')
    if len(lines)>2: bad.append('lines')
    if max(len(l) for l in lines)>30: bad.append('linechars')
    if max(px)>SAFE: bad.append('px')
    fails+=bool(bad)
    for a in arms: tot[(s,a)]=tot.get((s,a),0)+w
    # gap check per arm
    for a in arms:
        k=(s,a)
        if k in prev:
            g=round(on-prev[k],2)
            if 0<g<0.5 or g<0: bad.append(f'gap{g}')
        prev[k]=off
    print(f"{s} {i:4} {on:5.2f}-{off:5.2f} d={d:4.2f} w={w} ch={ch} w/s={wps:.2f} cps={cps:4.1f} min={mn:.2f} px={'/'.join(map(str,px))} {'FAIL '+','.join(bad) if bad else 'ok'}")
for k,v in sorted(tot.items()): print(k, v, '+2 end =', v+2, 'OK' if v+2<=55 else 'OVER')
print('FAILS', fails)
