"""The town as an organ, "The Bell" 3:55 to 4:30: all twelve instruments in one picture. town(t, v): t = frame, v = list of twelve loudnesses 0..1.
1 drainpipe 2 kettle 3 keyhole 4 bottles 5 chimneys 6 trumpet 7 gloves 8 cheese 9 shutters 10 shirts 11 weathercock 12 lamps
python3 town.py out.png"""
import sys, random

from cast import *; import cast, harbour as hb, bell
from math import sin,cos,pi
S_=dict(a='#3f5f62',a_s='#294449',b='#5a4a48',b_s='#3b3135',c='#34545a',c_s='#213b42',d='#66604f',d_s='#454238',roof='#26343c',roof_s='#18232a',trim='#8b8a78',win='#e0b44c',win_l='#f3dc92',dark='#16252c',door='#6d2f2a',door_s='#4a1f1c',street='#35585c',street_l='#5f8a86',glass='#6f9a8a',glass_s='#4a6e66')
VP=(1790.,612.)                                                  # where the street runs to
def per(x,y0):
    """height at x of a line that starts at y0 on the left edge of house A (x=300) and runs to the vanishing point"""
    return y0+(VP[1]-y0)*(x-300)/(VP[0]-300)
def Q(x0,x1,a,b): return f"M {x0},{per(x0,a)} L {x1},{per(x1,a)} L {x1},{per(x1,b)} L {x0},{per(x0,b)} Z"
def ring_(p,x,y,r,n=3,a0=-1.0,a1=1.0,w=1.3,al=1.):
    """a voice: cut arcs that leave the thing"""
    for i in range(n):
        q=r+i*r*.42; L=' '.join(f"{'M' if j==0 else 'L'} {x+q*cos(u)},{y+q*sin(u)}" for j,u in enumerate(np.linspace(a0,a1,9))); p.line(L,w*(1-.2*i),c=C['wind_l'],taper=.15,a=al*(1-.25*i))
def window(p,x0,x1,a,b,lit=True,cross=True,frame=None):
    p.shape(Q(x0-7,x1+7,a-7,b+7),frame or S_['trim'],w=.8); p.fill(Q(x0,x1,a,b),S_['win'] if lit else S_['dark'])
    if lit: p.fill(f"M {x0},{per(x0,a)} L {x0+(x1-x0)*.55},{per(x0,a)} L {x0},{per(x0,b)} Z",S_['win_l'],.55,clip=Q(x0,x1,a,b))
    p.line(Q(x0,x1,a,b),.8)
    if cross: m=(x0+x1)/2; p.line(f"M {m},{per(m,a)} L {m},{per(m,b)}",1.3,taper=.9); p.line(f"M {x0},{per(x0,(a+b)/2)} L {x1},{per(x1,(a+b)/2)}",1.3,taper=.9)
def shutter(p,x,a,b,w,open_,side,c='#7c3a33'):
    """hinge at x, side -1 left / 1 right, open 0 = shut (covers the window) .. 1 = flat on the wall"""
    k=cos(pi*open_)*-1; e=x+side*w*k; dy=22*sin(pi*open_); y0,y1=per(x,a),per(x,b); z0,z1=per(e,a)-dy*.4,per(e,b)+dy
    p.shape(f"M {x},{y0} L {e},{z0} L {e},{z1} L {x},{y1} Z",c,w=.9)
    for i in range(1,6): u=i/6; p.line(f"M {x+(e-x)*.14},{y0+(y1-y0)*u} L {x+(e-x)*.86},{z0+(z1-z0)*u}",.6)
def kettle(p,v,t):
    j=v*3*sin(t*2.2)
    p.shape("M -40,-4 L -46,-40 L -24,-66 L 26,-68 L 46,-40 L 40,-4 Z",C['must'],"M -50,0 L -16,0 L -22,-70 L -50,-70 Z",C['must_s']); p.shape("M 40,-30 L 66,-58 L 78,-58 L 74,-46 L 44,-12 Z",C['must'],w=.9)
    p.line("M -34,-58 Q -40,-104 0,-106 Q 40,-104 32,-60",2.2,taper=.9)
    with p.push(0,-12*v*abs(sin(t*1.3)),1,rot=j*3): p.shape("M -24,-64 L 26,-66 L 16,-78 L -14,-77 Z",C['must_s'],w=.9); p.fill("M -4,-78 L 6,-78 L 5,-88 L -3,-88 Z",p.ink_col)
    if v>.05: p.fill(f"M 78,-54 L {78+70*v},-92 L {96+92*v},-78 L {90+70*v},-60 L {78+104*v},-46 L 80,-44 Z",C['wind_l'],.9); p.line(f"M 80,-52 L {78+66*v},-84",.7,c=C['wind_s'])
def bottle(p,h,full,v,t,i):
    w=30; p.shape(f"M {-w},0 L {-w-2},{-h*.62} L -12,{-h*.80} L -12,{-h} L 13,{-h-1} L 13,{-h*.80} L {w+2},{-h*.60} L {w},0 Z",S_['glass'],f"M {-w-4},4 L -12,4 L -14,{-h} L {-w-4},{-h} Z",S_['glass_s']); y=-h*.58*full
    p.fill(f"M {-w+4},{y+3*sin(t+i)} L {w-3},{y-3*sin(t+i)} L {w-5},-5 L {-w+5},-5 Z",'#2f5a55',.9); p.line(f"M {-w+4},{y+3*sin(t+i)} L {w-3},{y-3*sin(t+i)}",.7); p.fill(f"M 14,{-h*.52} L 21,{-h*.50} L 20,-22 L 14,-24 Z",C['wind_l'],.75); p.fill(f"M -14,{-h-2} L 15,{-h-3} L 14,{-h+9} L -14,{-h+10} Z",p.ink_col)
def glove_(p,v,t,flip=1):
    """a washing-up glove, pegged at the cuff: empty it hangs, v fills it to the fingertips and it conducts"""
    f=.35+.65*v; w=10*f; c,cs=(C['must_l'],C['must'])
    F=[(-34,96,-26,62),(-13,108,-7,74),(10,106,10,72),(31,92,27,58)]                   # root x,y, how far it spreads, length
    pal=f"M -24,0 L -28,30 L {-38-6*f},62 L {-42-4*f},100 L 0,116 L {40+4*f},98 L {38+6*f},60 L 27,30 L 24,0 Z"
    for x,y,dx,l in F:
        a=dx*.017*f+.10*v*sin(t*.5+x*.05); X=x+l*sin(a)*1.0; Y=y+l*cos(a); n=(cos(a),-sin(a)); q=f"M {x-n[0]*w},{y-n[1]*w} L {X-n[0]*w*1.1},{Y-n[1]*w*1.1} L {X+sin(a)*w-n[0]*w*.4},{Y+cos(a)*w-n[1]*w*.4} L {X+sin(a)*w+n[0]*w*.5},{Y+cos(a)*w+n[1]*w*.5} L {X+n[0]*w*1.1},{Y+n[1]*w*1.1} L {x+n[0]*w},{y+n[1]*w} Z"; p.shape(q,c,w=.9)
    k=flip; th=f"M {30*k},44 L {(66+14*f)*k},{58-10*f} L {(86+12*f)*k},{62-14*f} L {(82+10*f)*k},{84-10*f} L {(56+8*f)*k},{88} L {36*k},92 Z"; p.shape(th,c,w=.9)
    p.shape(pal,c,"M -60,0 L -14,0 L -20,130 L -60,130 Z",cs); p.shape("M -30,-6 L 30,-8 L 31,16 L -31,18 Z",C['red'],w=.9)
def shirt(p,c,c_s,v,t,k=0):
    a=v*16*sin(t*.5+k); p.shape(f"M -40,0 L -16,8 L 14,8 L 40,0 L {96+a},{64-a} L {74+a},{84-a} L 44,56 L 50,{168+a*.4} L {-46},{172-a*.4} L -44,56 L {-80-a},{92+a} L {-100-a},{70+a} Z",c,"M -110,0 L -22,0 L -26,190 L -110,190 Z",c_s); p.line("M 0,10 L 2,120",.7); p.line("M -24,150 L -10,120",.6)
def trousers(p,c,c_s,v,t):
    a=v*20*sin(t*.5+1); p.shape(f"M -40,0 L 40,0 L {52+a},176 L {16+a},180 L 2,70 L {-14-a*.6},184 L {-50-a*.6},178 Z",c,"M -60,0 L -18,0 L -30,190 L -80,190 Z",c_s)
def peg(p,x,y): p.shape(f"M {x-5},{y-13} L {x+5},{y-14} L {x+6},{y+14} L {x-4},{y+15} Z",W_c,w=.6)
W_c='#a08058'
def trumpet(p,v):
    p.line("M -70,-6 L 40,-6",3.4,taper=1); p.line("M -70,-6 L 40,-6",1.8,c=C['must_l'],taper=1); p.line("M -36,-6 Q -52,26 -20,26 L 12,26 Q 34,24 26,-6",3.4,taper=1); p.line("M -36,-6 Q -52,26 -20,26 L 12,26 Q 34,24 26,-6",1.8,c=C['must_l'],taper=1)
    p.shape("M 34,-14 L 62,-22 L 88,-46 L 90,34 L 62,12 L 34,2 Z",C['must'],"M 30,0 L 100,4 L 100,50 L 30,50 Z",C['must_s'],w=.9); [p.fill(f"M {x-4},-8 L {x-4},-28 L {x+5},-28 L {x+5},-8 Z",p.ink_col) for x in (-14,2,18)]; p.fill("M -80,-12 L -68,-10 L -68,-2 L -80,0 Z",p.ink_col)
    with piv(p,-24,26,-16*v): p.line("M -24,26 L -30,48",.8); p.shape("M -48,48 L -14,46 L -12,70 L -46,72 Z",C['white'],w=.7); p.line("M -40,58 L -22,57",.7)
def cheese(p,v,t):
    p.shape("M -84,0 L -84,-54 L 70,-78 L 88,-60 L 88,0 Z",C['must_l'],"M -90,4 L -90,-24 L 100,-34 L 100,4 Z",C['must']); p.line("M -84,-54 L 88,-60",.8)
    for x,y,r in ((-56,-30,11),(-20,-20,14),(20,-38,10),(54,-22,13)): p.fill(f"M {x-r},{y} L {x-r*.4},{y-r} L {x+r*.7},{y-r*.8} L {x+r},{y+r*.3} L {x+r*.2},{y+r} L {x-r*.7},{y+r*.7} Z",p.ink_col)
    # the mouse means it seriously
    with p.push(6,-68,1.05): p.shape("M -28,0 L -34,-22 L -16,-42 L 8,-46 L 26,-34 L 50,-24 L 30,-14 L 26,0 Z",'#8d8a86',"M -40,0 L -10,0 L -10,-50 L -40,-50 Z",'#625f60',w=.9); p.shape("M -2,-42 L -10,-64 L 10,-70 L 18,-46 Z",'#a78d88',w=.8); p.line("M 20,-32 L 30,-29",1.2); p.fill("M 46,-28 L 55,-24 L 47,-20 Z",p.ink_col); p.line("M -30,-6 Q -66,-4 -70,-34",1.6,taper=.2); p.line(f"M 6,-6 L 14,{26+4*sin(t)}",2.6,c='#8d8a86',taper=.8); p.line(f"M -14,-4 L -22,{34-4*sin(t)}",2.6,c='#8d8a86',taper=.8)
def cock(p,v,t):
    r=30*v*sin(t*.4); p.line("M 0,0 L 0,-84",2.0,taper=.9); p.line("M -36,-40 L 36,-40",1.2,taper=.9); [p.fill(f"M {x-5},-46 L {x+5},-46 L {x+5},-34 L {x-5},-34 Z",p.ink_col) for x in (-36,36)]
    with piv(p,0,-84,0,sx=max(.35,cos(math.radians(r)))):
        p.shape("M -14,-104 L -34,-140 L -62,-162 L -92,-152 L -72,-140 L -104,-124 L -76,-116 L -98,-94 L -58,-92 L -30,-66 L 8,-60 L 36,-76 L 48,-108 L 46,-134 L 66,-134 L 50,-150 L 30,-156 L 16,-142 L 14,-116 Z",C['iron_l'],"M -110,-60 L -110,-100 L -20,-96 L 20,-84 L 50,-90 L 40,-50 Z",C['iron'],w=1.1)
        p.fill("M 16,-148 L 14,-172 L 26,-160 L 34,-176 L 42,-160 L 54,-166 L 50,-148 L 30,-154 Z",C['red']); p.line("M 16,-148 L 14,-172 L 26,-160 L 34,-176 L 42,-160 L 54,-166 L 50,-148",.7); p.fill("M 46,-132 L 56,-130 L 52,-112 L 44,-118 Z",C['red']); p.fill("M 34,-146 L 41,-146 L 41,-139 L 34,-139 Z",C['white']); p.line("M -46,-118 L -10,-88",.7); p.line("M -52,-134 L -16,-104",.7); p.line("M -2,-60 L -2,-84",1.4,taper=.9)
def lamp(p,x,y,k,v,t,i):
    f=v*sin(t*.6+i)*.5
    with p.push(x,y,k): p.shape("M -9,0 L -6,-250 L 7,-250 L 10,0 Z",C['iron'],w=.8); p.shape("M -20,0 L -14,-20 L 14,-20 L 22,0 Z",C['iron'],w=.8); p.shape("M -28,-252 L -40,-328 L 40,-330 L 30,-252 Z",S_['win_l'],"M -50,-330 L -14,-330 L -8,-250 L -50,-250 Z",S_['win'],w=.8); p.fill(f"M -10,-256 L {-16+30*f},-280 L {26*f+4},-316 L {18+20*f},-280 L 12,-256 Z",'#fff7d8'); p.shape("M -48,-326 L 0,-364 L 48,-328 Z",C['iron'],w=.8)
def thread(p,L,w=2.,a=1.):
    """his breath: a pale cut ribbon through points"""
    d="M {},{} ".format(*L[0]); n=len(L)
    for i in range(1,n-1): m=((L[i][0]+L[i+1][0])/2,(L[i][1]+L[i+1][1])/2) if i<n-2 else L[-1]; d+=f"Q {L[i][0]},{L[i][1]} {m[0]},{m[1]} "
    p.line(d,w*1.9,c=C['wind_s'],taper=.05,a=.55*a); p.line(d,w,c=C['wind_l'],taper=.05,a=a)
def ground(p):
    p.fill(f"M -10,{per(-10,905)} L 1340,{per(1340,905)} L 1930,700 L 1930,1090 L -10,1090 Z",S_['street']); g=f"M -10,{per(-10,905)} L 1340,{per(1340,905)} L 1930,700 L 1930,1090 L -10,1090 Z"
    hb.dry(p,(0,740,1920,1080),S_['street_l'],46,2,(60,260),(3,9),.22,5,g); hb.dry(p,(0,840,1920,1090),hb.B['ground_d'],40,3,(80,300),(3,10),.45,9,g)
    R=random.Random(3)
    for i in range(44):
        v=R.random()**1.4; x=R.uniform(0,1900); y=1070-300*v; k=1-.75*v
        if y<per(x,905)+16: continue
        p.line(f"M {x},{y} L {x+58*k},{y-5*k} L {x+66*k},{y+16*k}",1.0*k+.35,c=hb.B['ground_d'],corner=20)
def house(p,x0,x1,top,c,cs,base=905,side=0,seed=1):
    q=Q(x0,x1,top,base); p.shape(q,c,None); p.fill(f"M {x0},{per(x0,top)} L {x0+(x1-x0)*.16},{per(x0,top)} L {x0+(x1-x0)*.10},{per(x0,base)} L {x0},{per(x0,base)} Z",cs,clip=q); p.fill(Q(x0,x1,top,top+46),cs,clip=q); p.fill(Q(x0,x1,base-34,base),cs,clip=q)
    R=random.Random(seed)
    for _ in range(int((x1-x0)/26)): x=R.uniform(x0+20,x1-50); y=R.uniform(top+60,base-60); k=1-.6*(x-300)/1490; p.line(f"M {x},{per(x,y)} L {x+30*k},{per(x+30*k,y)} L {x+30*k},{per(x+30*k,y+16)}",.7,c=cs)
def town(t=0.,v=None,gale=True):
    v=[1.]*12 if v is None else v; p=Pen(1920,1080,'#17343c'); p.lw=4
    for k,s_,im in hb.layers():
        if k=='sky': p.c.drawImage(im,-240,-150,skia.SamplingOptions(skia.FilterMode.kLinear))
    # sea, far quay, a ship that listens
    p.fill("M 1200,600 L 1930,596 L 1930,730 L 1200,760 Z",hb.B['water']); hb.dry(p,(1250,602,1920,700),hb.B['water_l'],36,-1,(40,200),(2,5),.55,3)
    with p.push(1752,612,.62): p.fill("M -120,0 L -96,-34 L 96,-36 L 128,-52 L 104,4 Z",'#17323a'); p.line("M -30,-34 L -30,-210",2,c='#17323a',taper=.9); p.line("M 44,-34 L 44,-180",2,c='#17323a',taper=.9); p.fill("M -26,-196 L 30,-160 L 26,-70 L -26,-60 Z",'#5f8583'); p.fill("M -34,-190 L -80,-60 L -34,-60 Z",'#4d7373'); p.fill("M 48,-170 L 92,-130 L 88,-60 L 48,-56 Z",'#5f8583'); p.fill("M -84,-44 L -72,-44 L -72,-36 L -84,-36 Z",S_['win_l'])
    ground(p); p.fill("M 1340,752 L 1930,700 L 1930,716 L 1340,770 Z",S_['trim']); p.line("M 1340,752 L 1930,700",1.); p.line("M 1340,770 L 1930,716",.8)
    # ---- D: the dairy
    house(p,1140,1336,250,S_['d'],S_['d_s'],seed=4); p.shape(f"M 1122,{per(1122,262)} L 1160,{per(1160,120)} L 1318,{per(1318,120)} L 1356,{per(1356,262)} Z",S_['roof'],f"M 1110,{per(1122,262)} L 1200,{per(1200,120)} L 1100,300 Z",S_['roof_s'])
    window(p,1166,1300,520,770,cross=False); 
    with p.push(1234,per(1234,768),.50): cheese(p,v[7],t)
    p.shape(f"M 1152,{per(1152,452)} L 1316,{per(1316,452)} L 1332,{per(1332,452)+34} L 1140,{per(1140,452)+44} Z",C['sail'],w=.9); [p.fill(f"M {1152+i*33},{per(1152+i*33,452)} L {1168+i*33},{per(1168+i*33,452)} L {1164+i*37},{per(1164+i*37,452)+41-i*1.5} L {1142+i*39},{per(1142+i*39,452)+43-i*1.6} Z",C['red']) for i in range(5)]
    # ---- C: the shop with the trumpet, the cock on top
    house(p,900,1140,130,S_['c'],S_['c_s'],seed=3); p.shape(f"M 880,{per(880,140)} L 1016,{per(1016,-150)} L 1160,{per(1160,140)} Z",S_['c'],f"M 880,{per(880,140)} L 1016,{per(1016,-150)} L 950,{per(950,150)} Z",S_['c_s']); p.shape(f"M 866,{per(866,160)} L 1016,{per(1016,-184)} L 1174,{per(1174,160)} L 1160,{per(1160,186)} L 1016,{per(1016,-124)} L 884,{per(884,192)} Z",S_['roof'])
    with p.push(1016,per(1016,-176),.98): cock(p,v[10],t)
    window(p,990,1046,40,150,True)
    window(p,930,1096,500,776,cross=False); 
    with p.push(996,per(996,770)-8,.80): p.shape("M -52,10 L -46,-60 L -30,-84 L -26,-104 L 8,-104 L 12,-84 L 30,-62 L 36,10 Z",'#8c7a66',"M -60,10 L -22,10 L -22,-110 L -60,-110 Z",'#655646',w=.9); p.shape("M -28,-104 L -30,-138 L -8,-152 L 16,-138 L 12,-104 Z",'#a8937b',w=.9); p.shape(f"M -54,{-132-4*v[5]} L 38,{-140-10*v[5]} L 34,{-150-10*v[5]} L 14,{-154-8*v[5]} L 10,{-184-8*v[5]} L -28,{-180-6*v[5]} L -30,{-148-5*v[5]} L -52,{-142-4*v[5]} Z",'#23282f',w=.9)
    with p.push(1052,per(1052,690),.62): trumpet(p,v[5])
    p.shape(Q(914,1118,440,478),C['must_s'],w=.9); [p.line(f"M {930+i*24},{per(930+i*24,452)} L {944+i*24},{per(944+i*24,466)}",1.6,c=C['must_l']) for i in range(7)]
    # ---- B: shutters, three chimneys
    for i,(x,h,w) in enumerate(((690,104,52),(764,80,42),(826,58,32))):
        y=per(x,70); p.shape(f"M {x},{y+60} L {x+3},{y-h} L {x+w-2},{y-h+6} L {x+w},{y+60} Z",S_['b'],f"M {x-4},{y+60} L {x+w*.34},{y+60} L {x+w*.34},{y-h-10} L {x-4},{y-h-10} Z",S_['b_s']); p.shape(f"M {x-7},{y-h+4} L {x+w+6},{y-h+10} L {x+w+5},{y-h-9} L {x-6},{y-h-14} Z",S_['trim'],w=.9)
        for j in range(3):
            q=(j+((t*.02+i*.3)%1))/3; r=(14+20*q)*(1.25-.25*i); X=x+w/2+(40+34*i)*q+14*sin(q*4+i); Y=y-h-26-118*q*(1.0-.12*i); L=' '.join(f"{'M' if m==0 else 'L'} {X+r*1.5*cos(u)},{Y+r*.62*sin(u)}" for m,u in enumerate(np.linspace(0,2*pi,11)[:-1]))+' Z'; p.line(L,(2.6-1.6*q),c=C['wind_l'],taper=.6,a=(1-q)*v[4])
    house(p,640,900,150,S_['b'],S_['b_s'],seed=2); p.shape(f"M 618,{per(618,166)} L 662,{per(662,30)} L 878,{per(878,30)} L 922,{per(922,166)} Z",S_['roof'],f"M 600,{per(618,166)} L 720,{per(720,30)} L 600,0 Z",S_['roof_s'])
    for i,(x0,a,b,l) in enumerate(((676,238,384,1),(790,238,384,0),(676,470,616,0),(790,470,616,1))): 
        window(p,x0,x0+68,a,b,bool(l)); o=.80+.17*v[8]*sin(t*.52+(i%2)*pi+i//2); shutter(p,x0-4,a-4,b+4,42,o,-1); shutter(p,x0+72,a-4,b+4,42,.80-.17*v[8]*sin(t*.52+(i%2)*pi+i//2),1)
    p.shape(Q(716,800,690,905),S_['door'],Q(716,732,690,905),S_['door_s']); p.line(Q(738,784,712,790),.8); p.line(Q(738,784,816,886),.8); p.fill(f"M 786,{per(786,800)} L 793,{per(793,799)} L 793,{per(793,812)} L 786,{per(786,813)} Z",C['must'])
    # ---- A: kettle above, door with the keyhole below, the pipe at the corner
    house(p,300,640,-200,S_['a'],S_['a_s'],seed=1)
    window(p,404,560,150,388,cross=False); p.fill(f"M 404,{per(404,150)} L 440,{per(440,150)} L 424,{per(424,300)} L 404,{per(404,388)} Z",C['sail_s'],clip=Q(404,560,150,388)); p.shape(Q(386,580,392,416),S_['trim'],w=.9)
    with p.push(470,per(470,390),1.12): kettle(p,v[1],t)
    p.shape(Q(428,560,560,905),S_['trim'],w=.9); d=Q(442,548,580,905); p.shape(d,S_['door'],Q(442,466,580,905),S_['door_s']); [p.line(Q(462,530,a,b),.8) for a,b in ((604,704),(760,880))]
    kx,ky=520,per(520,734); p.fill(f"M {kx-15},{ky-24} L {kx+16},{ky-25} L {kx+15},{ky+34} L {kx-14},{ky+35} Z",C['must_s']); p.line(f"M {kx-15},{ky-24} L {kx+16},{ky-25} L {kx+15},{ky+34} L {kx-14},{ky+35} Z",.7)
    p.fill(f"M {kx-8},{ky-10} L {kx},{ky-17} L {kx+8},{ky-10} L {kx+4},{ky} L {kx+9},{ky+24} L {kx-9},{ky+24} L {kx-4},{ky} Z",S_['win_l']); p.fill(f"M {kx+4},{ky-14} L {kx+260},{ky+176} L {kx+130},{ky+230} L {kx-4},{ky+22} Z",S_['win_l'],.16+.14*v[2])
    # light of the windows on the street
    for q in ("M 930,824 L 1096,796 L 1190,850 L 990,896 Z","M 1166,790 L 1300,768 L 1386,800 L 1230,832 Z"): p.fill(q,S_['win'],.26)
    # the pipe: gutter, bends, mouth at his hood
    b=v[0]*5*sin(t*.5); P_=f"M 312,-20 L 312,190 L {298-b},240 L {298-b},470 L 300,548 L 262,604"
    p.line(P_,11.5,taper=1); p.line(P_,8.6,c='#6f8780',taper=1); p.line("M 306,-20 L 306,190 L 292,240 L 292,470 L 293,544 L 258,596",2.2,c='#a9bcb0',taper=1)
    p.line("M 306,700 L 306,900",11.5,taper=1); p.line("M 306,700 L 306,900",8.6,c='#6f8780',taper=1); p.fill("M 284,694 L 296,706 L 304,692 L 314,708 L 328,694 L 328,690 L 284,688 Z",p.ink_col)
    [p.shape(f"M {x-28},{y-9} L {x+28},{y-9} L {x+28},{y+9} L {x-28},{y+9} Z",C['iron'],w=.8) for x,y in ((312,120),(298,330),(306,770))]
    with p.push(262,604,1,rot=34): p.shape("M -26,-10 L 26,-10 L 34,30 L -34,30 Z",'#6f8780',"M -40,-10 L -8,-10 L -10,30 L -40,30 Z",'#48605c'); p.fill("M -34,24 L 34,24 L 28,34 L -28,34 Z",p.ink_col)
    # ---- line with gloves and shirts, from C to a pole
    p.shape("M 1846,1090 L 1852,60 L 1876,58 L 1886,1090 Z",hb.B['front']); LN=lambda u:(1130+(1862-1130)*u,214+(110-214)*u+96*4*u*(1-u)*.62); d="M "+" L ".join(f"{LN(u)[0]},{LN(u)[1]}" for u in np.linspace(0,1,24)); p.line(d,1.5,c=C['rope'],taper=.9)
    sw=v[9]*5*sin(t*.5)
    for i,(u,f) in enumerate(((.10,lambda:glove_(p,v[6],t,-1)),(.238,lambda:glove_(p,v[6],t,1)),(.468,lambda:shirt(p,C['sail'],C['sail_s'],v[9],t)),(.668,lambda:trousers(p,'#4d6b72','#344a50',v[9],t)),(.84,lambda:shirt(p,'#b0793f','#7d5328',v[9],t,2)))):
        x,y=LN(u); 
        with p.push(x,y,.92,.92,rot=(16+7*sin(t*.5) if i==0 else -16+7*sin(t*.5+pi) if i==1 else 0)*v[6]+sw*(1 if i>1 else 0)): f()
        [peg(p,x+q,y+4) for q in ((-15,15) if i<2 else (-32,32))]
    # ---- lamps along the quay, the last one by the water
    for i,(x,k) in enumerate(((1404,.62),(1498,.50),(1576,.40),(1640,.32),(1692,.255),(1734,.20))): y=752-(x-1340)*.088+4; p.fill(f"M {x-60*k},{y} L {x+70*k},{y-6*k} L {x+110*k},{y+34*k} L {x-90*k},{y+40*k} Z",S_['win'],.32); lamp(p,x,y,k,v[11],t,i)
    # ---- wall with bottles, the dog looks into the last one
    p.shape("M 596,1090 L 606,986 L 1566,958 L 1600,1090 Z",'#4b6668',"M 590,1090 L 604,1016 L 1580,990 L 1610,1090 Z",'#2c464b'); [p.line(f"M {x},{984-(x-652)*.03+q} L {x+52},{983-(x-652)*.03+q} L {x+50},{1010-(x-652)*.03+q}",.9,c='#22383d') for x,q in ((690,30),(800,44),(930,28),(1040,50),(1190,34),(1320,48),(1440,30))]
    for i,(h,f) in enumerate(((150,.2),(138,.38),(144,.55),(128,.72),(140,.9))):
        with p.push(676+i*88,988-i*2.6,1.,rot=2.5*v[3]*sin(t*.8+i)): bottle(p,h,f,v[3],t,i)
        if v[3]>.1 and i in (1,3): ring_(p,676+i*88,988-i*2.6-h-14,16,3,-2.5,-.65,1.1,v[3])
    with p.push(1252,968,-.98,.98,rot=-3): bell.stand(p,t*.4)
    # ---- he: listens with his whole body
    if gale:
        with p.push(150,1068,.60,.60): boot(p,1.4); cast.gale(p,eye=.05,brow=-.5,mouth=0,na=16,nf=-26,nh=20,fa=36,ff=26,fh=-30,flap=.4+.2*sin(t*.3),head=(4,20,6))
    # ---- his breath: out of the pipe, along the street, a turn at every voice
    thread(p,[(196,640),(214,652),(230,646),(244,630)],1.6); thread(p,[(190,668),(212,676),(232,662),(248,640)],1.2)
    thread(p,[(330,-40),(352,10),(430,60),(566,150),(622,290),(612,430),(588,560),(600,690),(690,700),(800,650),(900,480),(1010,462),(1106,500),(1170,560),(1290,540),(1420,476),(1560,540),(1680,560),(1840,548)],1.7)
    thread(p,[(905,474),(948,350),(900,190),(920,30),(1040,0),(1130,60),(1128,230),(1200,420),(1340,440),(1500,410),(1680,350),(1820,262)],1.3,.9)
    for x,y,a in ((618,250,.4),(520,718,-.2),(1118,634,.2)): ring_(p,x,y,16,2,a-.7,a+.7,1.1,.9)
    return p
if __name__=='__main__': town(3.).save(sys.argv[1] if len(sys.argv)>1 else 'town.png')
