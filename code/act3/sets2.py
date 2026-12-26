"""her kitchen, half past six"""
from sets import *
K=3.6
def jar(P,x,y,w,h,c,c2,lid='#b8564a'): P.fill(R(x,y-h,w,h),'#b9c6c4','#7f8fa0',tex=.03,line=2.4); P.fill(R(x+4,y-h*.72,w-8,h*.72-4),c,c2,tex=.12); P.fill(R(x+3,y-h-12,w-6,14),lid,'#6d2f3f',tex=.04,line=2.4); P.fill([(x+6,y-h+6),(x+13,y-h+6),(x+13,y-10),(x+6,y-10)],'#ffffff',a=.35)
def pan(P,x,y,r,c='#8a5f52'): P.line([(x,y-r-60),(x,y-r)],5,'#5a4658'); P.fill([(x+math.cos(a)*r,y+math.sin(a)*r) for a in np.linspace(0,6.283,17)[:-1]],c,'#4a3040',tex=.06,line=3); P.fill([(x+math.cos(a)*r*.78,y+math.sin(a)*r*.78) for a in np.linspace(0,6.283,17)[:-1]],'#6c4a4c','#3d2a3a',tex=.05,line=1.6); P.fill([(x-r*.5,y-r*.5),(x-r*.1,y-r*.66),(x-r*.4,y+r*.1)],'#d9a88a',a=.35,soft=3)
def back():
    f='/tmp/act3_kback.npy'
    if os.path.exists(f): return np.load(f)
    w,h=int(620*K),int(280*K); P=Pt(w,h,60); rng=np.random.default_rng(5); P.fill(R(0,0,w,h),'#e3b070','#c98a62',tex=.06)
    for x in range(0,w,58): P.fill(R(x,0,29,h),'#eec088','#d49a6c',tex=.05,a=.55)
    y0=int(h*.47)
    for r in range(12):                                      # tiles
        for c in range(int(w/62)+1): P.fill(R(c*62+(r%2)*31-31,y0+r*48,60,46),('#8fb0a4','#7fa39c','#a3beab')[int(rng.integers(0,3))],'#6b8c92',tex=.07,line=1.3,lc='#4d6470')
    P.fill(R(0,y0-14,w,18),'#a35f48','#6f3d44',tex=.05,line=2.6)
    # window, the street going orange outside
    x,y,ww,hh=820,120,560,420; P.fill(R(x-34,y-34,ww+68,hh+68),'#f0e0c2','#b99a92',tex=.05,line=3.4); 
    for i,(a,b) in enumerate((('#4a3f78','#b8607c'),('#b8607c','#f49a62'),('#f49a62','#ffd08a'))): P.fill(R(x,y+i*hh/3,ww,hh/3+2),a,b,tex=.02)
    xx=x
    while xx<x+ww: q=rng.uniform(40,90); t=rng.uniform(60,170); q=min(q,x+ww-xx); P.fill(R(xx,y+hh-t,q,t),'#6a4470','#8a5478',tex=.04,line=1.4); [P.fill(R(xx+8+k*18,y+hh-t+16,9,13),'#ffd183') for k in range(int(q/22)) if rng.random()<.6]; xx+=q
    for q in(.5,): P.line([(x+ww*q,y),(x+ww*q,y+hh)],15,'#e2cfb4'); P.line([(x,y+hh*q),(x+ww,y+hh*q)],15,'#e2cfb4')
    P.L.shape([(x,y,1),(x+ww,y,1),(x+ww,y+hh,1),(x,y+hh,1)],None,3.4,c=(28,20,36)); P.fill([(x-60,y-60,1),(x+230,y-60,1),(x+170,y+110),(x+60,y+230),(x-40,y+330),(x-60,y+340,1)],'#c9524a','#8a3246',tex=.06,line=3); P.fill([(x+ww+60,y-60,1),(x+ww-230,y-60,1),(x+ww-170,y+110),(x+ww-60,y+230),(x+ww+40,y+330),(x+ww+60,y+340,1)],'#c9524a','#8a3246',tex=.06,line=3)
    for k in range(4): P.line([(x-30+k*56,y-56),(x-30+k*34,y+250-k*56)],2,'#6d2640',1); P.line([(x+ww+30-k*56,y-56),(x+ww+30-k*34,y+250-k*56)],2,'#6d2640',1)
    P.fill(R(x-80,y-76,ww+160,26),'#8d5a42','#5a3440',tex=.05,line=3); P.fill(R(x-50,y+hh+34,ww+100,24),'#f4e6cc','#b99a92',tex=.05,line=3)
    # basil on the sill
    P.fill([(x+70,y+hh-46,1),(x+150,y+hh-46,1),(x+138,y+hh+34,1),(x+82,y+hh+34,1)],'#c96a42','#83403f',tex=.05,line=2.8)
    for _ in range(16): a,b=rng.uniform(-62,62),rng.uniform(-90,6); P.fill([(x+110+a+22*math.cos(t),y+hh-50+b+15*math.sin(t)) for t in np.linspace(0,5.4,7)],('#5f9a4c','#417a48','#86b45c')[int(rng.integers(0,3))],line=1.6)
    # shelves
    for sy,x0,x1 in((190,90,690),(400,90,690),(210,1560,2160)): 
        P.fill(R(x0,sy,x1-x0,20),'#a5654a','#6d3d42',tex=.06,line=3); P.fill(R(x0,sy+20,x1-x0,16),'#1c1430',a=.35)
        for q in(x0+30,x1-60): P.fill([(q,sy+20),(q+22,sy+20),(q+6,sy+66)],'#7a4640',line=2.4)
        xx=x0+18
        while xx<x1-70:
            q=rng.uniform(44,74); t=rng.uniform(60,120); jar(P,xx,sy,q,t,*(('#c9452f','#7d2636'),('#d9a03c','#8d5a3c'),('#6d9a4c','#3c5a48'),('#e6d6b8','#a48a88'),('#7c4a8a','#4a2c5c'),('#c97a42','#7a4040'))[int(rng.integers(0,6))],lid=('#b8564a','#d8b04a','#4f7a80')[int(rng.integers(0,3))]); xx+=q+rng.uniform(6,24)
    P.line([(1540,300),(2190,300)],7,'#4a3a4c'); [pan(P,1600+i*130,430+(i%2)*14,(54,44,60,40,50)[i],('#c97a52','#6a6480','#c97a52','#6a6480','#8a5f52')[i]) for i in range(5)]
    P.air(w*.52,h*.36,760,560,'#ffd79a',.28); P.air(0,h,700,700,'#3a1c3c',.42); P.air(w,h*.1,520,900,'#3a1c3c',.32); P.air(w,h,700,600,'#3a1c3c',.38); o=P.out(); np.save(f,o); return o
def side(left=1):
    f='/tmp/act3_kside%d.npy'%left
    if os.path.exists(f): return np.load(f)
    w,h=int(420*K),int(280*K); P=Pt(w,h,61+left); P.fill(R(0,0,w,h),'#c98f62','#a06a58',tex=.06)
    for x in range(0,w,58): P.fill(R(x,0,29,h),'#d6a070','#ab755c',tex=.05,a=.5)
    if left:                                                 # the door to the street
        x,y,ww,hh=520,150,420,858; P.fill(R(x-34,y-34,ww+68,hh+34),'#f0e0c2','#a98a8a',tex=.05,line=3.4); P.fill(R(x,y,ww,hh),'#3f7a78','#28485c',tex=.06,line=3.2); P.fill(R(x+50,y+50,ww-100,260),'#f49a62','#ffcf8a',tex=.03,line=3); P.line([(x+ww/2,y+50),(x+ww/2,y+310)],10,'#3f7a78'); 
        for q in(400,620): P.fill(R(x+50,y+q,ww-100,180),'#1c1430',a=.22,line=2.4)
        P.fill([(x+ww-46+16*math.cos(a),y+430+16*math.sin(a)) for a in np.linspace(0,6,10)],'#e8c45a',line=2.4); P.fill(R(120,260,240,14),'#8d5a42','#5a3440',line=2.6)
        for i,(c,c2) in enumerate((('#4a5a7c','#2c3352'),('#b9584a','#6d2c42'))): P.fill([(160+i*100,274,1),(220+i*100,274,1),(250+i*100,620),(230+i*100,700),(150+i*100,700),(134+i*100,620)],c,c2,tex=.06,line=3)
    else:
        P.fill(R(180,120,420,300),'#a5654a','#6d3d42',tex=.06,line=3); [P.fill(R(200+(i%4)*98,144+(i//4)*130,84,112),('#e0d2ba','#8fb0a4','#c9743f')[i%3],'#6b5a72',tex=.05,line=2.4) for i in range(8)]
    P.air(0 if not left else w,h*.5,500,900,'#ffc98a',.22); P.air(w if not left else 0,h,700,700,'#3a1c3c',.5); o=P.out(); np.save(f,o); return o
def floor_():
    f='/tmp/act3_kfloor.npy'
    if os.path.exists(f): return np.load(f)
    s_=2.4; w,h=int(620*s_),int(620*s_); P=Pt(w,h,66); rng=np.random.default_rng(2); q=int(48*s_)
    for i in range(int(w/q)+1):
        for j in range(int(h/q)+1): P.fill(R(i*q,j*q,q,q),('#d8b890','#a8584e')[(i+j)%2],('#b8947e','#7c3c48')[(i+j)%2],tex=.08,line=1.6,lc='#5a3440')
    P.air(w/2,h*.2,500,420,'#ffe0a4',.35); P.air(w/2,h,900,500,'#3a1c3c',.4); o=P.out(); np.save(f,o); return o
KF=((90,40,60),9000.)
def kitchen(cam,sh=(.82,.76,.84)):
    """room 620 wide, 280 high; back wall at z=-200, open towards +z"""
    d=np.zeros((H,W,3),np.float32); d[:]=(70,38,58); B=back(); F=floor_()
    q=F.shape[0]//4
    for i in range(4): hang(d,cam,'kfl%d'%i,F[i*q:(i+1)*q],(-310,0,-200+i*155),(620,0,0),(0,0,155))
    hang(d,cam,'kback',B,(-310,280,-200),(620,0,0),(0,-280,0)); L=side(1); hang(d,cam,'ksl',L,(-310,280,220),(0,0,-420),(0,-280,0)); Rr=side(0); hang(d,cam,'ksr',Rr,(310,280,-200),(0,0,420),(0,-280,0))
    return np.clip(d,0,255).astype(np.uint8)
