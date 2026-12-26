"""Grandmother Eats: her waltz, played by an orchestra with very big feet"""
import sys
src=open('/home/claude/show/act3/snd8.py').read(); i=src.index('def music():'); src=src[:i].replace('ep8.py','ep9.py').replace("Band('pl8'","Band('pl6'"); exec(src)
MG='E2 r G2 B2 A2 G2 A2 r C3 B2 A2 F#2 G2 r B2 E3 D3 B2 C3 A2 F#2 G2 r r'.split()
def bigwaltz(f0,f1,bt=8.,v=104,k0=0,top=1):
    """the same tune, four storeys up"""
    k=0
    while f0+k*bt<f1-2:
        f=f0+k*bt; q=(k+k0)%24; bar=(k+k0)//3%8
        if (k+k0)%3==0: n('tu',f,bt*.9,up(BA[bar],-12) if BA[bar][-1]=='3' else BA[bar],v); n('bd',f,6,0,v+6); n('tim',f,6,'E2' if BA[bar][0]!='A' else 'A2',v-10); n('cym',f,10,0,v-30)
        else: ch('hn',f,bt*.5,CA[bar],v-16); ch('st',f,bt*.45,CB[bar] if 0 else CA[bar],v-18); n('sn',f,3,0,v-28)
        if MG[q]!='r': n('tb',f,bt*.92,up(MG[q],12),v-4); n('bs',f,bt*.92,up(MG[q],12),v-6); (n('tp',f,bt*.9,up(MG[q],24),v-12),n('pic',f,bt*.9,up(MG[q],36),v-34)) if top else None
        k+=1
def bossa9(f0,f1,v=60):
    k=0; C_=('E3 G#3 B3 D#4','E3 G#3 B3 D#4','F#3 A3 C#4 E4','F#3 A3 C#4 E4'); M_='G#4 r B4 A4 G#4 r F#4 r A4 r C#5 B4 A4 r G#4 r'.split()
    while f0+k*7<f1-2:
        f=f0+k*7
        if k%8 in(0,3,6): n('ub',f,9,('E2','B2','F#2','B2')[k//4%4],v+12)
        if k%8 in(1,3,6): ch('gt',f,4,C_[k//8%4],v-6)
        if M_[k%16]!='r': n('vib',f,8,M_[k%16],v)
        n('jsh',f,3,0,v-10); k+=1
def music():
    a=A['a1']; three(a,a+58,'a',7.6,60); [n('cl',a+f,d,p,66) for f,d,p in((60,6,'F#4'),(67,10,'G4'))]; ch('tr',a+76,36,'E4 F4',54); [n('pz',a+f,3,p,68) for f,p in((80,'A#4'),(86,'B4'),(92,'A#4'),(98,'B4'),(104,'C5'))]
    a=A['a2']; n('fl',a+12,14,'B4',56); n('cel',a+34,6,'D#5',60); n('pz',a+43,3,'B3',66); [n('tim',a+48+k*2,2,'E2',44+k*6) for k in range(7)]; n('gl',a+62,14,'G6',78); ch('sl',a+62,22,'G3 B3 D4 G4',74); [n('hp',a+63+k*1.4,6,p,72) for k,p in enumerate('G4 B4 D5 G5 B5 D6 G6'.split())]
    a=A['a3']; [n('st',a+k*2,2,up('E4',k//2),76+k*2) for k in range(22)]; [n('tim',a+k*2,2,'E2',60+k*2) for k in range(22)]; n('scr',a+14,34,0,108)
    a=A['a4']; change(a-6,('bs','tb','tp'),118); hit(a+22,'E2 B2 E3 G3',122,6); [n('st',a+26+k,1,up('E4',k*2),90+k*2) for k in range(13)]
    a=A['a5']; [n('tim',a+k*2,2,'E2',56+k*4) for k in range(13)]; ch('tr',a,28,'E3 F3 A#3',74); hit(a+28,'E2 F2 B2 E3 G3 B3 E4',126,14); n('gong',a+28,40,0,112); bigwaltz(a+48,a+104,9.2,106)
    a=A['b1']; [(n('tu',a+f,10,p,112),n('bd',a+f,8,0,118),n('tim',a+f,8,'E2',110)) for f,p in((2,'E2'),(20,'E2'))]; bigwaltz(a+28,a+82,9.,88,6,0); n('gl',a+86,14,'E6',88); n('cel',a+88,10,'B6',74)
    a=A['b2']; 
    for i,(p,q) in enumerate((('E4','G#4'),('F#4','A4'),('G#4','B4'),('A4','C#5'))): n('pz',a+i*28+1,4,p,78); n('ub',a+i*28+1,6,('E2','F#2','G#2','A2')[i],84); ch('cel',a+i*28+8,10,q+' '+up(q,4)+' '+up(q,7),78); n('gl',a+i*28+8,10,up(q,24),70); ch('vib',a+i*28+8,12,up(q,0)+' '+up(q,7),72)
    a=A['b3']; n('clp',a+8,4,0,120); n('clp',a+16,4,0,124); hit(a+8,'E2 B2',100,3); hit(a+16,'E2 B2 E3',108,3); [n('tbf',a+f,6,p,86) for f,p in((26,'E4'),(38,'G4'))]; roll(a+44,a+56,50,104)
    bossa9(A['c1'],A['c4'],92); bigwaltz(A['c4'],A['d1'],8.,92,0,0)
    a=A['d1']; [n('st',a+k*1.5,1.5,('E5','F5','E5','D#5')[k%4],78) for k in range(56)]; [n('xy',a+k*3,2,('E5','G5','A#5','G5')[k%4],72) for k in range(28)]; hit(a+38,'E2 A#2 E3 F3',116,5); n('tbf',a+48,12,'E4',94); [n('tu',a+f,6,'E2',104) for f in(0,14,28)]
    a=A['d2']; drums(a,a+24,8,94,False); bass(a,a+24,8,96); n('gl',a+36,10,'E6',76); [n('hp',a+38+k,6,p,66) for k,p in enumerate('E4 G#4 B4 E5 G#5'.split())]; [n('bcl',a+f,4,p,74) for f,p in((58,'B3'),(64,'A#3'))]; [n('pz',a+f,3,p,68) for f,p in((74,'E4'),(80,'F4'))]; n('tri',a+86,20,0,84); ch('cel',a+86,12,'E5 G#5 B5',80); [n('tp',a+f,d,p,92) for f,d,p in((98,3,'E4'),(102,3,'G#4'),(106,9,'B4'))]
    a=A['d3']; [n('cl',a+k*1.6,1.6,up('E4',k),76+k) for k in range(12)]; change(a+14,('bs','tp'),114)
    a=A['d4']; [n('jsh',a+14+k*2,2,0,60+k*2) for k in range(20)]; [n('st',a+14+k*1.4,1.4,up('E4',k//2),68+k) for k in range(28)]; [n('tim',a+50+k*2,2,'E2',56+k*8) for k in range(8)]; hit(a+66,'E2 B2 E3 G3',118,5); [n('st',a+67+k*.9,.9,up('E4',k),92) for k in range(26)]; n('sld',a+66,20,0,90) if 0 else None
    a=A['e1']; ch('tr',a,40,'E4 F4',56); n('pic',a+8,4,'G6',80); [n('pz',a+f,3,p,66) for f,p in((16,'E4'),(24,'F4'),(32,'F#4'))]; n('bn',a+40,8,'B2',80); three(a+58,a+74,'a',5.4,56); [(n('oca',a+f,3,p,84),n('wb',a+f,2,1,80)) for f,p in((84,'E5'),(98,'G5'))]; [n('cb',a+108+k*3.3,3.3,up('E2',k),70+k*4) for k in range(12)]; [n('tim',a+108+k*1.6,1.6,'E2',40+k*3) for k in range(25)]; ch('tr',a+112,36,'E3 F3 B3 C4',84)
    a=A['e2']; hit(a,'E2 F2 A#2 E3',127,16); [(n('tu',a+f,9,p,122),n('dig',a+f,9,'E2',110) if 1 else None,n('tb',a+f,9,up(p,12),104)) for f,p in((0,'E2'),(10,'F2'),(20,'E2'),(30,'D#2') if 0 else (30,'F2'),(40,'E2'),(50,'E2'),(60,'E2'))]; n('gong',a,60,0,116); n('scr',a+20,40,0,96)
    a=A['e3']; [n('cl',a+k*1.2,1.2,up('E6' if 0 else 'B5',-int(k*.38)-(k%2)*1),88-k*.4) for k in range(60)]; [n('pic',a+k*1.2+.6,1.2,up('B6' if 0 else 'E6',-int(k*.38)),70-k*.3) for k in range(60)]; [n('xy',a+k*4,3,('E5','A#4','D5','G#4')[k%4],74) for k in range(18)]
    a=A['f1']; hit(a+14,'E2 A#2',100,3); hit(a+35,'E2 F2',98,3); [n('pz',a+f,3,p,66) for f,p in((46,'E4'),(52,'G4'))]; (n('oca',a+60,3,'E5',84),n('wb',a+60,2,1,78)); three(a+76,a+96,'a',6.6,56); hit(a+98,'E2 F2 B2 E3',118,8); [n('gui',a+110+k*3,2,0,60) for k in range(2)]
    a=A['f2']; three(a,a+40,'ab',6.8,66); ch('tr',a+22,24,'E4 F4',46); hit(a+46,'E2 B2',84,2); [n('cui',a+f,4,0,66) for f in(54,58)]; n('pz',a+73,4,'E4',80); [n('xy',a+83,3,'F5',90)]; [n('tim',a+96+k*1.6,1.6,'E2',46+k*4) for k in range(20)]; [n('st',a+100+k*1.6,1.6,up('E4',k),60+k*4) for k in range(17)]
    a=A['f3']; hit(a+8,'E2 F2 B2 E3 G3',122,6); [n('tim',a+k*1.5,1.5,'E2',90) for k in range(5)]; bigwaltz(a+22,a+50,4.7,110,18); hit(a+50,'E2 B2 E3 G#3 B3 E4',124,9); n('wb',a+61,2,1,90)
    b.save()
def mix():
    from fcs import FC
    k=Kit('pl6',N); F=FC(k)
    a=A['a1']; F(a,'liquid_sloshing_inside_canister',-10,.8,-.2,cut=52,loop=1,fo=.2); [F(a+18+q*7,'knob_clicky_turn',-4,.8,-.2,cut=7) for q in range(4)]
    a=A['a2']; F(a+62,'sipping',-1,.8,cut=14)
    a=A['a3']; [F(a+f,'silverware_dropped',-3,1.,p,cut=14) for f,p in((16,-.3),(18,.4))]
    a=A['a4']; F(a+8,'fudge_pop',2,.5); F(a+18,'fudge_pop',3,.42); F(a+26,'woosh',0,.45)
    a=A['a5']; F(a+2,'rumbling',-2,.9,cut=28,fi=.2,loop=1); [F(a+8+q*4,'wood_hit',-4,.6,(-.3,.3)[q%2]) for q in range(5)]; F(a+28,'crashing_through_debris',6,.5,room=.7); F(a+28,'body_fall_with_lots_of_bass',6,.45,room=.7); F(a+30,'wood_break',5,.6,room=.6)
    a=A['b1']; [F(a+f,'body_fall_with_lots_of_bass',6,.42,room=.9) for f in(2,20)]
    a=A['b2']; [F(a+i*28+8,'ding',-7,1.+.12*i) for i in range(4)]
    a=A['b3']; [(F(a+f,'slap',4,.45,room=.9),F(a+f,'body_fall_with_lots_of_bass',2,.6,room=.7)) for f in(8,16)]; [F(a+f,'cloth_mask_removed',-3,.6,p,cut=9) for f,p in((26,-.3),(38,.3))]
    a=A['c1']; [F(a+q*5.5,'sugar',0,.8,.1,cut=5) for q in range(8)]
    a=A['c2']; [F(a+q*16+6,'velcro',-3,.6,-.3,cut=8) for q in range(3)]
    a=A['c3']; [F(a+22+q*2,'object_dropped_in_water',-3,.7+.04*q,.2,cut=9) for q in range(9)]
    a=A['c4']; F(a,'water_moving_through',-5,.6,.1,cut=72,loop=1,fo=.2); F(a+4,'metal_sliding',-9,.5,.1,cut=20)
    a=A['d1']; [F(a+f,'body_fall_with_lots_of_bass',3,.45,room=.8) for f in(0,14,28,42)]; F(a+6,'scream',-12,1.1,-.4,cut=26,fo=.3,room=.6); F(a+12,'scream',-13,.85,.4,cut=26,fo=.3,room=.6); F(a+45,'metal_latch',0,.6); F(a+50,'woosh',-1,.5,cut=22)
    a=A['d2']; [F(a+q*6,'footstep_dirt',-3,1.1,-.6+q*.15) for q in range(4)]; F(a+34,'metal_latches',-2,1.); F(a+46,'glass_ding',-8,1.4); 
    a=A['d3']; F(a+2,'drinking_and_swallowing',0,1.2,cut=18); F(a+28,'fudge_pop',2,.6)
    a=A['d4']; [F(a+14+q*5,'liquid_sloshing_inside_canister',-3,1.1+.05*q,-.1,cut=5) for q in range(8)]; F(a+36,'bubbles',-5,1.4,cut=30,fo=.1); F(a+66,'fudge_pop',5,.8); F(a+66,'air_duster',0,.8,cut=26,fo=.3); F(a+66,'splash_big',-2,1.4)
    a=A['e1']; F(a+8,'object_dropped_in_water',0,1.2); F(a+42,'sipping',2,.6,room=.6,cut=12); F(a+54,'gulp',5,.55,room=.7); F(a+72,'pipe_backup',-2,.6,cut=12,room=.6); [(F(a+f,'fudge_pop',3,.7,room=.7),F(a+f,'balloon_bounce',0,.6,cut=8,room=.6)) for f in(84,98)]; F(a+108,'pipe_backup',2,.45,cut=40,fi=.2,room=.7); F(a+110,'balloon',-1,.5,cut=36,fi=.2)
    a=A['e2']                                                # nobody recorded one this size, so: a frog of an engine, pushed through a room
    np=k.np; SR=k.SR; T=int(3.0*SR); t=np.arange(T)/SR; f0=62*(1+.10*np.sin(2*np.pi*3.1*t)+.05*np.sin(2*np.pi*7.3*t))*np.exp(-t*.16); ph=2*np.pi*np.cumsum(f0)/SR; r_=np.random.RandomState(4); jit=np.interp(t,np.arange(0,3.1,.012),r_.uniform(.45,1.,len(np.arange(0,3.1,.012)))); src_=np.tanh(4*(np.sin(ph)+.6*np.sin(2*ph+.4)+.4*np.sin(3*ph)))*jit; from scipy.signal import butter,sosfilt
    out=0
    for fc,q,g_ in((240,.5,1.),(520,.35,.8),(1050,.25,.45),(2300,.25,.16)): s_=butter(2,[fc*(1-q/2),fc*(1+q/2)],'band',fs=SR,output='sos'); out=out+g_*sosfilt(s_,src_)
    env=np.minimum(1,t/.05)*np.clip((2.75-t)/.7,0,1)*(.8+.2*np.sin(2*np.pi*2.3*t)); y=np.tanh(out*2.4)*env; y=y/np.abs(y).max()*.8; k.raw(a,y,-1.); o_=int(a/24*SR); L_=min(len(y),len(k.room)-o_); k.room[o_:o_+L_]+=y[:L_,None]*.8
    F(a+4,'rumbling',2,.8,cut=60,fi=.1,fo=.5,loop=1); [F(a+f,'silverware_chaos',-12,.7,p,cut=30,fo=.3,room=.8) for f,p in((6,-.6),(20,.6),(34,-.3))]
    a=A['e3']; F(a,'balloon_let_out_air',3,1.,cut=84,fo=.15); F(a+70,'crashing_through_debris',-6,1.1,cut=14)
    a=A['f1']; F(a+14,'body_fall',2,.9,-.3); F(a+14,'chair_squeak',-3,1.,-.3,cut=10); F(a+35,'splash_big',2,1.,.2); F(a+60,'fudge_pop',-3,1.3,-.3); F(a+98,'wood_hitting_ground',5,.6,room=.7); F(a+98,'crashing_through_debris',2,.7,room=.6)
    a=A['f2']; F(a+45,'slap',-6,1.4,cut=5); F(a+72,'sipping',-1,1.1,cut=8); F(a+88,'gulp',2,.9); F(a+98,'rumbling',-1,1.,cut=30,fi=.4,fo=.05,loop=1)
    a=A['f3']; F(a,'rumbling',1,.9,cut=9,fo=.05); F(a+8,'crashing_through_debris',5,.5,room=.8); F(a+22,'body_fall_with_lots_of_bass',6,.42,room=.9)
    lv=dict(a1=-22,a2=-22,a3=-17,a4=-15.5,a5=-15.5,b1=-16.5,b2=-20.5,b3=-18,c1=-19,c2=-19,c3=-19,c4=-16.5,d1=-16.5,d2=-19.5,d3=-16.5,d4=-17.5,e1=-21,e2=-17.5,e3=-19,f1=-21,f2=-20.5,f3=-15); k.out([(q,LEN[q],lv[q]) for q in ORD],air=.35)
music(); mix()
