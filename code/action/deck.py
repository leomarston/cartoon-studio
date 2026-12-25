"""The ship close up for "The Bell": captain in his hammock, the horn at his elbow, the ship's boy asleep at the wheel. python3 deck.py out.png"""
import sys, random
from cast import *; import harbour as hb
W_=dict(d='#5b4434', s='#3d2c22', l='#7a5e48', line='#2a1d17')
K=dict(coat='#33475a', coat_s='#212f3d', skin='#c08a68', skin_s='#93604a', beard='#b9b4a2', beard_s='#8b8778', brass=C['must'], brass_s=C['must_s'], net='#a08c6a')
def captain(p, br=0.0, roll=0.0, elbow=0.0):
    """a very big man in a very small hammock. br 0..1 breath, roll 0..1 turns over, elbow 0..1 lands on the horn. Ropes run from -430,-330 to 430,-330"""
    b=10*br; sag=roll*16
    p.line(f"M -430,-330 Q -340,-250 -262,{-206+sag}",3.0,c=K['net'],taper=.9); p.line(f"M 430,-330 Q 340,-250 262,{-206+sag}",3.0,c=K['net'],taper=.9)
    # belly, the highest mountain on the ship
    bl=f"M -190,{-190+sag} L -150,{-262-b} L -84,{-312-b*1.6} L 0,{-330-b*2} L 84,{-306-b*1.6} L 146,{-250-b} L 206,{-196+sag} L 150,-120 L -140,-120 Z"
    p.shape(bl,K['coat'],f"M -200,{-190+sag} L -110,{-240-b} L -60,{-300-b} L -40,{-340-b*2} L -240,-340 L -240,-120 L 60,-110 L -60,-180 Z",K['coat_s'])
    for x,y in ((-40,-284),(4,-292),(48,-284)): grommet(p,x,y-b*1.7,8); p.fill(f"M {x-6},{y-b*1.7} L {x},{y-6-b*1.7} L {x+6},{y-b*1.7} L {x},{y+6-b*1.7} Z",K['brass'])
    p.line(f"M 22,{-326-b*2} L 26,{-240-b}",.9)
    # boots over the edge
    for x,a in ((214,14),(258,-8)):
        with p.push(x,-206+sag,1.25,rot=a): p.shape("M -26,30 L -24,-22 L 18,-24 L 20,-6 L 44,2 Q 52,10 46,24 L 40,32 Z",'#3a2a22',"M -30,30 L -14,-24 L -30,-30 Z",'#241a15')
    # head on the left, hat over the eyes, beard hangs out and moves with the snore
    with piv(p,-210,-216,-26*roll,dy=sag):
        p.shape("M -284,-196 L -288,-250 L -262,-292 L -214,-302 L -176,-280 L -164,-236 L -178,-196 L -226,-180 Z",K['skin'],"M -300,-210 L -250,-216 L -190,-206 L -160,-230 L -160,-170 L -300,-170 Z",K['skin_s'])
        p.shape("M -240,-254 L -262,-226 L -250,-212 L -226,-216 L -218,-244 Z",K['skin'],w=.9)                          # nose
        w=26*br; q=f"M -286,-222 L -258,-214 L -226,-222 L -196,-214 L -168,-232 L -166,-180 L -184,-118 L {-196+w},-58 L {-212+w*1.4},-84 L {-226+w*1.8},-22 L {-244+w*1.4},-80 L {-262+w},-48 L -276,-120 L -294,-172 Z"
        p.shape(q,K['beard'],f"M -300,-190 L -250,-180 L -180,-190 L -160,-190 L -190,-60 L -300,-60 Z",K['beard_s']); p.line(f"M -250,-190 L {-246+w},-120",.7); p.line(f"M -214,-196 L {-214+w},-126",.7)
        p.fill(f"M -244,-204 L -222,-208 L -218,{-196+6*br} L -240,{-190+6*br} Z",p.ink_col)
        with piv(p,-226,-280,-6*br+18*roll): p.shape("M -322,-272 L -276,-290 L -262,-344 L -196,-352 L -170,-300 L -128,-284 L -176,-262 L -270,-256 Z",'#2a333c',"M -330,-272 L -280,-276 L -130,-276 L -170,-250 L -280,-246 Z",'#171d23'); p.fill("M -270,-298 L -176,-306 L -170,-290 L -274,-282 Z",K['brass']); p.shape("M -236,-336 L -222,-350 L -208,-338 L -222,-322 Z",K['brass'],w=.7)
    if elbow<.5: captain_arm(p,b,elbow)
    # the net holds all that, just
    n=f"M -262,{-206+sag} L -196,{-160+sag} L -100,{-116+sag} L 0,{-100+sag} L 100,{-114+sag} L 196,{-158+sag} L 262,{-206+sag} L 210,-86 L 110,-40 L 0,-26 L -110,-40 L -206,-88 Z"
    p.shape(n,K['net'],f"M -262,-150 L -100,-86 L 80,-70 L 262,-130 L 262,0 L -262,0 Z",'#7a6a4e')
    for i in range(9): x=-190+i*46; p.line(f"M {x},{-158+abs(i-4)*-10+sag+34} L {x+40},{-56-abs(i-4)*8}",.8,c='#5b4d38'); p.line(f"M {x+20},{-150-abs(i-4)*8+sag+34} L {x-18},{-56-abs(i-4)*8}",.8,c='#5b4d38')
    p.line(f"M -262,{-206+sag} L -196,{-160+sag} L -100,{-116+sag} L 0,{-100+sag} L 100,{-114+sag} L 196,{-158+sag} L 262,{-206+sag}",1.5)
    if elbow>=.5: captain_arm(p,b,elbow)
def captain_arm(p,b,elbow):
    """rests on the belly; when he turns over it falls out over the edge, full length, onto the horn"""
    with piv(p,-128,-236-b,-6-10*elbow,sy=1+.40*elbow):
        p.shape("M -152,-262 L -104,-262 L -86,-196 L -100,-120 L -148,-118 L -160,-196 Z",K['coat'],"M -170,-262 L -136,-250 L -140,-110 L -170,-110 Z",K['coat_s'])
        p.shape("M -148,-120 L -100,-122 L -92,-84 L -108,-58 L -122,-72 L -130,-52 L -146,-66 L -156,-88 Z",K['skin'],"M -160,-120 L -136,-110 L -140,-50 L -170,-60 Z",K['skin_s']); p.shape("M -154,-134 L -96,-136 L -96,-116 L -152,-114 Z",K['brass'],w=.8)
def horn(p, blow=0.0, post=52):
    """brass foghorn on a post: bag below, mouth up. blow 0..1"""
    p.shape(f"M -46,0 L -34,{-post} L 36,{-post-2} L 50,0 Z",W_['l'],f"M -50,0 L -14,0 L -12,{-post-6} L -50,{-post-6} Z",W_['d'])
    p.push(0,190-post)
    h=40-22*blow; p.shape(f"M -40,-196 L 42,-196 L {54+10*blow},{-196-h*.5} L 40,{-196-h} L -38,{-196-h} L {-52-10*blow},{-196-h*.5} Z",'#6d2f2a',f"M -60,-196 L 60,-196 L 60,{-196-h*.4} L -60,{-196-h*.4} Z",'#4a1f1c')
    y=-196-h; p.shape(f"M -30,{y} L 32,{y} L 24,{y-22} L -22,{y-22} Z",K['brass'],w=.9)
    k=1+.22*blow; q=f"M -10,{y-22} L -18,{y-84} L -58,{y-116} L -128,{y-124} L {-128-70*k},{y-124-66*k} L {-128-66*k},{y-124+54*k} L -112,{y-82} L -30,{y-70} L 12,{y-22} Z"; p.shape(q,K['brass'],f"M 20,{y-20} L -30,{y-70} L -112,{y-92} L {-128-80*k},{y-100} L {-128-80*k},{y-124+70*k} L 20,{y} Z",K['brass_s'])
    p.shape(f"M {-128-70*k},{y-124-66*k} L {-128-46*k},{y-124-10} L {-128-66*k},{y-124+54*k} L {-128-88*k},{y-124-4} Z",K['brass_s'],w=.9)
    p.pop()
def cabinboy(p, awake=0, look=0):
    """hangs over the wheel asleep, mouth on a spoke; awake: throws himself on it. Wheel centre 0,-210"""
    with p.push(0,0):
        for i in range(8):
            with piv(p,0,-210,i*45+awake*38): p.shape("M -9,-210 L -8,-352 L -14,-372 L 0,-392 L 14,-372 L 8,-352 L 9,-210 Z",W_['l'],"M -20,-210 L -3,-210 L -3,-400 L -20,-400 Z",W_['d'],w=.9)
        for r0,r1,c in ((132,104,W_['d']),(40,0,K['brass'])):
            a=np.linspace(0,2*math.pi,25); o=np.stack([r0*np.cos(a),-210+r0*np.sin(a)],1); cs=[(o,True)]
            if r1: cs.append((np.stack([r1*np.cos(-a),-210+r1*np.sin(-a)],1),True))
            p.fill(cs,c); p.line(cs,1.0)
        p.shape("M -46,0 L -30,-120 L 30,-120 L 46,0 Z",W_['l'],"M -50,0 L -10,0 L -10,-130 L -50,-130 Z",W_['d'])
    if not awake:
        p.shape("M 60,-120 L 128,-140 L 156,-60 L 150,0 L 124,0 L 116,-50 L 104,0 L 74,0 L 78,-60 Z",'#4d6b72',"M 50,-120 L 90,-120 L 98,0 L 50,0 Z",'#344a50')
        p.shape("M 34,-300 L 96,-306 L 140,-250 L 146,-120 L 60,-104 L 44,-200 Z",C['sail'],"M 30,-300 L 66,-280 L 80,-110 L 30,-90 Z",C['sail_s']); [p.line(f"M {42+i*3},{-262+i*42} L {142},{-250+i*40}",3.2,c=C['red'],taper=.9) for i in range(4)]
        with p.push(24,-318,1,rot=-24):
            p.shape("M -46,-10 L -56,-54 L -26,-86 L 22,-86 L 50,-52 L 44,-8 L 10,12 L -24,10 Z",'#a8744f',"M -60,-10 L -20,-6 L 40,-14 L 40,20 L -60,20 Z",'#7c5238'); p.line("M -32,-34 L -20,-27 L -7,-34",1.5,corner=70); p.fill("M -34,-10 L -16,-12 L -14,4 L -30,6 Z",p.ink_col)
            p.shape("M -60,-52 L -40,-92 L -4,-112 L 40,-96 L 64,-50 L 58,-10 L 40,-44 L 14,-60 L -16,-56 L -40,-62 Z",'#5b2f22'); p.shape("M 4,-108 L 22,-142 L 44,-128 L 34,-98 Z",'#5b2f22',w=.9)
        p.shape("M 58,-286 L 98,-270 L 40,-212 L -30,-182 L -42,-206 L 16,-238 Z",C['sail'],w=1.0); p.shape("M -30,-182 L -42,-206 L -66,-196 L -56,-172 Z",'#a8744f',w=.9)
def deck(br=.5,roll=0.,elbow=0.,blow=0.,tilt=-3.5):
    p=Pen(1920,1080,'#17343c'); p.lw=4
    for k,s_,im in hb.layers():
        if k=='sky': p.c.drawImage(im,-760,-150,skia.SamplingOptions(skia.FilterMode.kLinear))
        if k=='far': p.fill("M 0,560 L 1920,560 L 1920,1080 L 0,1080 Z",hb.B['water']); hb.dry(p,(0,570,1920,820),hb.B['water_l'],70,-1,(60,300),(2,7),.5,3)
    # the rocks are already too close
    with p.push(130,640,3.1): p.fill("M -84,14 L -60,0 L 66,-2 L 92,12 L 40,24 L -50,26 Z",hb.B['water_l'],.7); p.shape("M -80,10 L -40,-34 L -22,-28 L -4,-96 L 18,-44 L 34,-60 L 72,10 Z",'#0f2027',"M -84,14 L -40,-40 L -26,-10 L -8,-100 L -6,14 Z",'#0a161b')
    with p.push(960,540,1.06,rot=tilt):
        p.push(-960,-540)
        fl="M -100,860 L 2040,812 L 2040,1300 L -100,1300 Z"; p.fill(fl,W_['d']); hb.dry(p,(-60,850,2000,1180),W_['l'],130,-2,(120,520),(3,12),.4,8,fl); p.line("M -100,860 L 2040,812",1.4)
        for i in range(7): p.line(f"M -100,{892+i*34+i*i*4} L 2040,{846+i*36+i*i*4}",.8,c=W_['line'])
        # rail
        p.shape("M -100,672 L 2040,640 L 2040,676 L -100,710 Z",W_['l'],"M -100,696 L 2040,664 L 2040,690 L -100,730 Z",W_['s'])
        for i in range(15): x=-60+i*146; p.shape(f"M {x},{706-i*2.2} L {x+26},{705-i*2.2} L {x+20},{760-i*2.8} L {x+30},{858-i*3.2} L {x-4},{859-i*3.2} L {x+6},{760-i*2.8} Z",W_['d'],w=.8)
        for x,w in ((330,74),(1262,82)): p.shape(f"M {x},{880-x*.022} L {x+6},-120 L {x+w-6},-120 L {x+w},{880-x*.022} Z",W_['l'],f"M {x-4},900 L {x+w*.36},900 L {x+w*.36},-120 L {x-4},-120 Z",W_['s']); [p.line(f"M {x+2},{y} L {x+w-2},{y-3}",2.4,c=K['net'],taper=.9) for y in (380,394,408)]
        p.shape("M 404,-120 L 1262,-120 L 1262,96 L 1150,150 L 1000,120 L 840,168 L 690,124 L 540,160 L 404,110 Z",C['sail'],"M 404,40 L 700,70 L 1000,50 L 1262,20 L 1262,200 L 404,200 Z",C['sail_s'])
        with p.push(778,904,1.0): horn(p,blow)          # its mouth is right under the beard
        with p.push(836,744,1.0): captain(p,br,roll,elbow)
        with p.push(1560,846,1.05): cabinboy(p)
        p.shape("M 1010,846 L 1016,776 L 1096,772 L 1106,842 Z",W_['l'],"M 1006,850 L 1040,850 L 1040,770 L 1006,770 Z",W_['d'])     # a barrel with his supper
        p.shape("M 1024,776 L 1030,752 L 1084,750 L 1090,772 Z",'#9aa39c'); p.shape("M 1040,752 L 1048,726 L 1062,740 L 1074,722 L 1078,750 Z",C['wind'],w=.8)
        p.pop()
    p.fill("M -10,1090 L -10,960 L 180,930 L 260,1000 L 420,1090 Z",hb.B['front']); p.line("M 1660,-20 Q 1740,420 1950,640",9,c=hb.B['front'],taper=1)
    return p
if __name__=='__main__':
    import cv2
    a,b=deck(.5),deck(.1,roll=.8,elbow=1.,blow=1.); im=[cv2.cvtColor(q.rgb(),cv2.COLOR_RGB2BGR) for q in (a,b)]
    cv2.imwrite(sys.argv[1] if len(sys.argv)>1 else 'deck.png',np.vstack(im))
