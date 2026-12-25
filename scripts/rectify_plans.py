"""Rectify the evacuation-plan photos onto the building's metre grid (numpy + Pillow).

Column marks printed on the plans are the control points. Their metre positions came from a
joint fit of the 3F, 8F and 10F photos to satellite control points; the east bays came out at
8.93 / 8.98 / 9.06 m, i.e. a 9 m structural grid. Output: references/floorplans/rectified/
with 1 m lines (red every 5 m), x east and z south, the same frame as building.py.
"""
import numpy as np
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'references/floorplans/rectified';OUT.mkdir(exist_ok=True)
# snapped structural grid in metres
gx=dict(W=2.5,AA=14,A=21.2,B=30.2,C=39.2,D=48.2);gz=dict(r0=1.8,r0w=5.3,r1=14.2,r2=22.7,r3=34.2)
c=lambda s,o=(100,60):{(a,b):(p+o[0],q+o[1]) for a,b,p,q in s}
P={2:c([('W','r0w',243,122),('W','r1',239,255),('W','r2',234,391),('AA','r1',400,252),('A','r1',505,252),('A','r2',507,389),('B','r2',645,389),('C','r2',785,388),('D','r2',924,388),('B','r3',648,580),('C','r3',793,580),('D','r3',935,580),('B','r1',643,250),('C','r1',782,250),('D','r1',917,248)]),
4:c([('W','r0w',226,153),('AA','r1',390,272),('A','r0',486,103),('B','r0',610,104),('C','r0',732,107),('D','r0',853,108),('A','r1',487,271),('B','r1',613,271),('C','r1',738,270),('D','r1',861,271),('A','r2',490,390),('B','r2',617,389),('C','r2',743,388),('D','r2',869,387),('B','r3',621,554),('C','r3',750,554),('D','r3',880,553)]),
5:c([('A','r0',513,113),('B','r0',648,113),('C','r0',780,115),('D','r0',913,116),('A','r1',513,296),('B','r1',649,296),('C','r1',785,295),('D','r1',919,296),('A','r2',513,427),('B','r2',651,426),('C','r2',790,426),('D','r2',927,426),('B','r3',655,608),('C','r3',798,608),('D','r3',943,610),('W','r0w',244,172),('W','r1',239,298),('AA','r1',407,296),('AA','r2',406,428)]),
6:c([('W','r0w',292,189),('A','r1',534,294),('B','r1',649,293),('C','r1',768,291),('D','r1',889,289),('A','r2',531,406),('B','r2',652,406),('C','r2',773,404),('B','r3',657,565),('C','r3',785,564),('D','r3',909,563),('AA','r1',436,295),('AA','r2',436,406)]),
7:c([('W','r0w',324,242),('W','r1',322,353),('AA','r2',480,490),('A','r1',571,372),('B','r1',687,371),('C','r1',801,369),('D','r1',912,369),('A','r2',572,490),('B','r2',689,488),('C','r2',805,488),('D','r2',917,487),('B','r3',693,661),('C','r3',813,660),('D','r3',930,658)]),
11:c([('AA','r1',355,198),('A','r1',473,196),('B','r1',619,193),('C','r1',770,190),('D','r1',934,186),('AA','r2',354,356),('A','r2',474,353),('B','r3',638,573),('C','r3',797,571),('D','r3',965,570)])}
O={3:{('x0','zS'):(293,682),('xE','zS'):(1067,678),('xSt','zS'):(387,682),('B','r3'):(757,648),('C','r3'):(892,648),('D','r3'):(1027,647),
 ('A','r2'):(620,478),('B','r2'):(750,477),('C','r2'):(880,477),('D','r2'):(1010,475),('A','r1'):(617,358),('B','r1'):(745,357),('C','r1'):(873,357),('D','r1'):(998,356),
 ('A','r0'):(617,192),('B','r0'):(741,190),('C','r0'):(866,190),('D','r0'):(991,190),('W','r0w'):(354,242),('AA','r1'):(518,360),('xWw','zWw'):(322,218),('xEp','zP'):(1022,165)},
8:{('xE','zS'):(1060,615),('xSt','zS'):(426,628),('B','r3'):(763,590),('C','r3'):(890,589),('D','r3'):(1022,587),('A','r2'):(636,410),('B','r2'):(761,406),('C','r2'):(886,403),
 ('AA','r2'):(539,412),('W','r2'):(386,415),('A','r1'):(635,275),('B','r1'):(758,271),('C','r1'):(881,268),('D','r1'):(1004,266),('AA','r1'):(537,279),('W','r1'):(386,284),
 ('W','r0w'):(383,148),('A','r0w'):(634,139),('xWw','zWw'):(361,122),('xEp','zN'):(1023,245)},
10:{('xE','zS'):(1101,614),('xSt','zS'):(325,614),('B','r3'):(740,577),('C','r3'):(896,577),('D','r3'):(1052,578),('W','r2'):(295,366),('AA','r2'):(475,369),('A','r2'):(592,369),('B','r2'):(734,369),
 ('C','r2'):(876,366),('D','r2'):(1026,364),('W','r1'):(308,228),('AA','r1'):(481,226),('A','r1'):(593,226),('B','r1'):(727,227),('C','r1'):(865,225),('D','r1'):(1010,224),('xWw','zN'):(281,209),('xEp','zN'):(1028,204)}}
for f in (3,8,10):P[f]={k:v for k,v in O[f].items() if k[0] in gx and k[1] in gz}
P[1]={(-.3,36.2):(335,689),(50.8,36.2):(1013,690),(21.6,36.2):(624,689),(49,0):(1043,166),(-.3,1.0):(300,176),(5.7,36.2):(423,688)}
def fit(src,dst):
    s=np.array(src,float);d=np.array(dst,float);A=[]
    for (a,b),(u,v) in zip(s,d):A+=[[a,b,1,0,0,0,-u*a,-u*b,-u],[0,0,0,a,b,1,-v*a,-v*b,-v]]
    A=np.array(A);sc=np.array([1,1,30,1,1,30,.02,.02,1]);h=np.linalg.svd(A*sc)[2][-1]*sc;return (h/h[-1]).reshape(3,3)
S=22;OX,OZ=3,3;W,Hh=57*S,42*S
ft=ImageFont.truetype('arial.ttf',15)
for f,pp in sorted(P.items()):
    src=[(gx[a],gz[b]) if isinstance(a,str) else (a,b) for a,b in pp];dst=list(pp.values());h=fit(src,dst)
    q=np.array([[a,b,1] for a,b in src])@h.T;q=q[:,:2]/q[:,2:];print(f,'rms m≈',round(float(np.sqrt(np.mean((q-np.array(dst))**2)))/15,2))
    k=2000/1300;M=np.diag([k,k,1])@h@np.array([[1/S,0,-OX],[0,1/S,-OZ],[0,0,1]]);M/=M[2,2]
    im=Image.open(ROOT/f'references/floorplans/floor_{f:02}.jpg').convert('RGB').transform((W,Hh),Image.Transform.PERSPECTIVE,tuple(M.ravel()[:8]),Image.Resampling.BICUBIC)
    ov=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(ov)
    for i in range(-3,54):
        d.line([((i+OX)*S,0),((i+OX)*S,Hh)],fill=(255,0,0,170) if i%5==0 else (0,110,255,55),width=1)
        if i%5==0:d.text(((i+OX)*S+2,1),str(i),fill=(255,0,0,255),font=ft)
    for j in range(-3,39):
        d.line([(0,(j+OZ)*S),(W,(j+OZ)*S)],fill=(255,0,0,170) if j%5==0 else (0,110,255,55),width=1)
        if j%5==0:d.text((2,(j+OZ)*S+1),str(j),fill=(255,0,0,255),font=ft)
    Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB').save(OUT/f'floor_{f:02}.jpg',quality=88)
