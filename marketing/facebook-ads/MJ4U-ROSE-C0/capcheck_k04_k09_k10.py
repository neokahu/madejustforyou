from PIL import ImageFont
F=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',76)
OUT=20; SAFE=950
C=[
('K04','H-A1','A',0.20,2.60,"Tom banned / Valentine's gifts,"),
('K04','H-A2','A',2.60,5.20,"but Nina got him / one anyway."),
('K04','H-B1','B',0.20,3.00,"Tom said no gifts / this year,"),
('K04','H-B2','B',3.00,5.20,"and he meant it."),
('K04','1','AB',5.20,7.50,"So Tom wouldn't / even look."),
('K04','2','AB',7.50,10.70,"But Nina held it up, / watching his face."),
('K04','3','AB',11.20,14.40,"It looked just like them, / names and all,"),
('K04','4','AB',14.90,17.40,"so Tom's stern face / gave up."),
('K04','5','AB',17.90,21.20,"Mr. No Gifts gave it / his own nightstand."),
('K04','6','AB',21.70,24.90,"The couple on it / gave Tom an idea,"),
('K04','7','AB',25.60,28.60,"so he carried Nina / just like them."),
('K09','H-A1','A',0.20,2.60,"After every / night shift,"),
('K09','H-A2','A',2.60,5.10,"Kim leaves Rae / a note here."),
('K09','H-B1','B',0.10,2.20,"On opposite shifts,"),
('K09','H-B2','B',2.20,5.10,"Kim and Rae talk / through notes here."),
('K09','1','AB',5.60,8.80,"They share a bed / but rarely wake together,"),
('K09','2','AB',9.30,12.20,"so the lamp says / goodnight for them,"),
('K09','3','AB',12.70,15.90,"with Kim's bun and / Rae's glasses on it."),
('K09','4','AB',16.40,19.60,"But they missed saying / it face to face,"),
('K09','5','AB',20.10,23.30,"so one Saturday, they / stayed up together"),
('K09','6','AB',28.30,31.50,"and finally said / goodnight face to face."),
('K10','H-A1','A',0.20,2.60,"Every Valentine's, / Zoe catches"),
('K10','H-A2','A',2.60,5.20,"her dads slow-dancing / by the stove."),
('K10','H-B','B',0.10,5.20,"Zoe's dads think she / never saw them dance."),
('K10','1','AB',5.20,8.40,"Zoe had always loved / that they still danced,"),
('K10','2','AB',8.90,12.10,"so she told them / with a gift, mid-dance:"),
('K10','3','AB',12.60,15.80,"the two of them, / with both their names."),
('K10','4','AB',16.30,19.20,"Caught mid-dance, Paul / knew she'd always seen."),
('K10','5','AB',19.70,22.60,"So they danced again / by the stove,"),
('K10','6','AB',23.40,26.40,"but this time, / they pulled Zoe in."),
]
def w(s): b=F.getbbox(s); return b[2]-b[0]+2*OUT
tot={}
for k,i,a,on,off,t in C:
    plain=t.replace(' / ',' ')
    n=len(plain.split()); d=off-on; ch=len(plain)
    mn=max(1.5,0.5+0.33*n)
    lines=t.split(' / ')
    ws=[w(l) for l in lines]
    ok = n<=8 and n/d<=2.5+1e-9 and ch/d<=17 and d>=mn-1e-9 and max(ws)<=SAFE and all(len(l)<=30 for l in lines)
    print(f"{k} {i:5} {on:5.2f}-{off:5.2f} n={n} d={d:.2f} wps={n/d:.2f} ch={ch} cps={ch/d:.1f} min={mn:.2f} px={'/'.join(map(str,ws))} len={'/'.join(str(len(l)) for l in lines)} {'OK' if ok else 'FAIL'}")
    for arm in a: tot.setdefault((k,arm),0); tot[(k,arm)]+=n
print(tot)
