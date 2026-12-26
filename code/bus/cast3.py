"""cast3.py: a snail, and what she has in her house. python3 cast3.py -> /tmp/bus3.jpg"""
from cast2 import *
SN,SND,SNL='#DDE86E','#A2B83F','#F2F7B0';HS,HSD,HSL='#F2804A','#B94A3C','#FFB27A'
Z3=dict(at=(0.,0.),e=0.,lid=(.45,.45),px=.4,py=0.,pr=1.,mouth='smile',st=0.,sl=1.,tuer=0.,licht=0.,zug=0.,hsq=1.,rauch=0.,sw=0.,gast=0.,kopf=(0.,0.),stl=1.)
def schnecke(c,q,lw=5.,t=0):
    """(0,0) is the floor under the middle of her. e: 0..1, how stretched she is just now. zug: somebody pulls her house up by that much. st: how far the eyes lean back"""
    q={**Z3,**q};G=Pic(c,lw);c.save();c.translate(*map(float,q['at']));e=q['e'];hx,hy=q['kopf'];X0,X1=-118-10*(1-e)*-1,112+26*e;zg=q['zug'];w=lambda i:3.2*sin(t*.35+i*1.3)
    H_=(X1+18+hx,-84-6*e+hy-zg*.30)                              # her head
    # the body: a sole that ripples, a neck, and if somebody pulls, chewing gum
    m=max(0.,min(1.,zg/160.));sole=[(X1+30,-4,0),(X1+20,0)]+[(lerp(X1,X0,i/6.),-1+(3 if i%2 else -1)+w(i)*.5) for i in range(1,6)]+[(X0-26,-3,0)];top=[(X0+20,-22),(-64+30*m,-40-zg*.45),(-50+34*m,-70-zg*.92)] if zg>4 else [(X0+20,-24),(-70,-44),(-20,-56)];top2=[(20-10*m,-70-zg*.92),(34-14*m,-40-zg*.45),(X1-34,-34)] if zg>4 else [(40,-50),(X1-34,-44)]
    bd=blob(sole+top+top2+[(X1-22,-64),(H_[0]-34,H_[1]+4),(H_[0]-20,H_[1]-20),(H_[0]+10,H_[1]-22),(H_[0]+28,H_[1]+2),(H_[0]+18,H_[1]+26),(X1+22,-36)])
    ST=[];sw=q['sw']
    for i,sg in enumerate((-1,1)): b=(H_[0]-6+sg*11,H_[1]-14);l=62*q['stl'];tp=(b[0]+sg*13-26*q['st']+sw*14,b[1]-l+abs(q['st'])*14);md=((b[0]+tp[0])/2+sw*5,(b[1]+tp[1])/2);ST.append(tp);G.group([(tube([b,md,tp],[7.5,6,6]),SN if sg>0 else mixc(SN,SND,.55))])
    G.group([(bd,SN)],[(blob([(X0-60,20,0),(X0-60,-14,0),(-20,-20),(X1-10,-18),(X1+60,-12,0),(X1+60,20,0)]),SND),(blob([(X1-30,-20),(X1-12,-60),(H_[0]-26,H_[1]+4),(H_[0]-6,H_[1]+30),(X1+4,-20)]),SNL,.0)])
    x,y=H_;mo=q['mouth']
    if mo=='smile': G.line([(x-8,y+7),(x+8,y+18),(x+26,y+5)],lw*.9,taper=(.6,.6))
    elif mo=='zu': G.line([(x+2,y+7),(x+12,y+8),(x+23,y+6)],lw*.8)
    elif mo=='o': G.group([(ell(x+14,y+8,6,8),'#6E3A4A')],lw=lw*.6)
    elif mo=='gaehn': G.group([(ell(x+10,y+6,12,15),'#6E3A4A')],[(ell(x+10,y+17,9,7),'#E07A84')],lw=lw*.7)
    G.group([(ell(x-14,y+1,7,5),'#F2A58A')],lw=0)
    for i,(ex,ey) in enumerate(ST):
        a=17;E=ell(ex,ey,a,a*1.05);G.fill(E,'#FFFDF4')
        def in_(): G.fill(ell(ex+q['px']*8,ey+q['py']*8,6*q['pr'],7*q['pr']),INK);L=q['lid'][i];yy=ey-a*1.05+2.1*a*L;(G.fill(R4(ex-30,ey-40,60,yy-ey+40),mixc(SN,SND,.35)),G.line([(ex-20,yy),(ex+20,yy)],lw*.8,taper=(1,1))) if L>.02 else None
        G.clip(E,in_);c.drawPath(E,skia.Paint(AntiAlias=True,Color=col(INK),Style=skia.Paint.kStroke_Style,StrokeWidth=lw*.8))
    # the house: round, with a chimney, a door and a window
    c.save();c.translate(-22+6*e,-34-zg);c.rotate(-3+3*e);c.scale(1/q['hsq']**.5,q['hsq'])
    G.group([(poly([(30,-150),(52,-142),(46,-100),(24,-108)]),'#8A5638'),(poly([(24,-160),(58,-148),(54,-138),(20,-150)]),'#A86C44')])
    sh=blob([(-92,6),(-104,-54),(-78,-116),(-14,-146),(56,-126),(92,-70),(86,-4),(40,14),(-40,16)]);G.group([(sh,HS)],[(blob([(-140,40,0),(-140,-120,0),(-86,-112),(-84,-40),(-30,-6),(60,2),(120,-10,0),(120,40,0)]),HSD),(blob([(30,-126),(70,-96),(76,-60),(58,-84)]),HSL)])
    sp=[polar((4,-62),a,74*(1-a/15.)) for a in np.linspace(.6,9.5,34)];G.line(sp,7.5,HSD,(.9,.4))
    # a door as small as a biscuit
    dx,dy=-6,14;G.group([(blob([(dx-24,dy,0),(dx-24,dy-38),(dx,dy-58),(dx+24,dy-38),(dx+24,dy,0)]),'#FFE9A0' if q['tuer']>.02 or q['licht'] else '#5E2A3A')],lw=lw*.9)
    k=1-.86*q['tuer'];G.group([(blob([(dx-24,dy,0),(dx-24,dy-38),(dx-24+24*k,dy-58*(.4+.6*min(1,k*1.4))),(dx-24+48*k,dy-38),(dx-24+48*k,dy,0)]),'#3E7FC4')],[(blob([(dx-40,dy+4,0),(dx-40,dy-60,0),(dx-12,dy-60),(dx-14,dy+4,0)]),'#2A5596')],lw=lw*.8);k>.4 and G.fill(ell(dx-24+40*k,dy-22,3,3),'#F2C14E')
    wx,wy=48,-58;G.group([(ell(wx,wy,21,21),'#FFE9A0' if q['licht'] else '#3A4A7E')],lw=lw*1.2)
    if q['gast']: G.clip(ell(wx,wy,19,19),lambda:[G.fill(blob([(wx+g*15-9+6*sin(t*.3+g*2),wy+24,0),(wx+g*15-8+6*sin(t*.3+g*2),wy-2-5*abs(sin(t*.4+g))),(wx+g*15+6*sin(t*.3+g*2),wy-11-5*abs(sin(t*.4+g))),(wx+g*15+8+6*sin(t*.3+g*2),wy-2-5*abs(sin(t*.4+g))),(wx+g*15+9+6*sin(t*.3+g*2),wy+24,0)]),'#B9603A') for g in(-1,0,1)])
    G.line([(wx-20,wy),(wx+20,wy)],lw*.6,taper=(1,1));G.line([(wx,wy-20),(wx,wy+20)],lw*.6,taper=(1,1))
    if q['rauch']:
        for i in range(3): u=((t+i*14)%42)/42.;G.group([(ell(42+14*sin(u*5+i),-164-70*u,5+11*u,5+10*u),'#F6EFE4')],lw=lw*.7) if u<.86 else None
    c.restore();c.restore();return H_
def schleim(c,x0,x1,y,a=.5): Pic(c).fill(blob([(x0,y-5),((x0+x1)/2,y-8),(x1,y-5),(x1,y+7),((x0+x1)/2,y+9),(x0,y+6)]),'#DDF0C0',a)
def schal(c,P,w=22,n=None,lw=5.):
    """something she knits. it gets longer"""
    G=Pic(c,lw);Q=spline(P,8.);cu=['#E8705A','#F2C14E','#3E9AA0','#F6EBD0'];d=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];pt=tube(Q,[w,w],False);sh=[]
    for i in range(int(d[-1]/34)+1):
        a,b=np.searchsorted(d,i*34.),np.searchsorted(d,i*34.+36);b=min(b,len(Q)-1)
        if b-a>=1: sh.append((tube(Q[a:b+1],[w+3,w+3],False,(0,0)),cu[i%4]))
    G.group([(pt,'#E8705A')],sh+[(tube([(p[0],p[1]+w*.75) for p in Q[::3]],[w*.36,w*.36],False),'#5A2A4A',.28)])
def stube(c,t):
    """inside the snail: rounder than one would think, and bigger"""
    G=Pic(c,5.,ink='#5A2A2E');G.fill(R4(-100,-100,2200,1400),'#7E3A34')
    for i,(rx,ry,cl) in enumerate(((1040,760,'#C9603E'),(900,640,'#E08A52'),(770,540,'#F2AE6A'))): G.fill(ell(960-20*i,470-10*i,rx,ry),cl)
    sp=[(960+(900-a*62)*cos(a),440+(620-a*44)*sin(a)) for a in np.linspace(3.4,9.6,60)];G.line(sp,16.,'#B9543A',(.8,.2))
    G.fill(blob([(-40,1200,0),(-40,860,0),(500,800),(960,786),(1420,800),(1960,860,0),(1960,1200,0)]),'#8A4A3A');[G.line([(960+(x-960)*.82,800+abs(x-960)*.03),(x,1090)],4.,'#6E3630',(1,1)) for x in range(-300,2300,170)]
    G.group([(ell(960,930,640,96),'#3E9AA0')],[(ell(960,930,560,78),'#F2E3C0'),(ell(960,930,500,66),'#3E9AA0')])
    # a round window: behind it, enormous, the bus
    x,y=1480,350;G.group([(ell(x,y,150,150),'#2F6F78')],lw=20,ink='#8A5638')
    def f(): c.save();c.translate(x-1900+300,y-560);c.scale(1.35,1.35);c.translate(-200,-130);c.drawImage(IMG['innen'],0,0,skia.SamplingOptions(skia.FilterMode.kLinear)) if 'innen' in IMG else None;c.restore()
    G.clip(ell(x,y,146,146),f)
    # lamp, pictures, shelf, a pot of something
    G.line([(960,-20),(960,150)],7.,'#5A2A2E',(1,1));G.group([(blob([(880,206,0),(916,140),(1004,140),(1040,206,0)]),'#F2C14E')],[(blob([(860,216,0),(890,130),(930,130),(916,216,0)]),'#C9862E')]);G.group([(ell(960,212,34,14),'#FFF8DC')]);G.fill(poly([(884,220),(1036,220),(1330,900),(590,900)]),'#FFF3C2',.20)
    for (px,py,w,h,r) in((330,300,150,120,-.06),(560,230,110,140,.05)): G.group([(rrect(px-w/2,py-h/2,w,h,8,r),'#8A5638')],[(rrect(px-w/2+13,py-h/2+13,w-26,h-26,4,r),'#CFE8F2')]);c.save();c.translate(px,py+16);c.scale(.30,.30);c.translate(0,20);schnecke(c,dict(lid=(.4,.4)),7.,0);c.restore()
    G.group([(rrect(210,500,320,22,6),'#8A5638')]);[G.group([(rrect(230+i*34,500-h,28,h,3),cl)],lw=4.) for i,(h,cl) in enumerate(((86,'#3E7FC4'),(70,'#E8705A'),(94,'#6A9A5E'),(78,'#F2C14E'),(88,'#8A5AB0')))];G.group([(ell(466,470,34,28),'#F6F1E6'),(tube([(496,470),(520,456),(526,440)],[7,6,5]),'#F6F1E6'),(ell(466,440,10,7),'#F6F1E6')],[(ell(452,482,34,22),'#C9C2D8')])
IMG={}
def sessel(c,x,y,s,cl='#3E7FC4',cd='#2A5596'):
    G=Pic(c,5.5);c.save();c.translate(x,y);c.scale(s,s);G.group([(blob([(-140,20,0),(-150,-150),(-120,-290),(0,-330),(120,-290),(150,-150),(140,20,0)]),cl)],[(blob([(-200,40,0),(-200,-340,0),(-70,-310),(-84,-120),(-60,40,0)]),cd)]);G.group([(rrect(-120,-60,240,70,20),cl)],[(R4(-140,-26,280,60),cd)]);c.restore()
def lehnen(c,x,y,s,cl='#3E7FC4',cd='#2A5596'):
    G=Pic(c,5.5);c.save();c.translate(x,y);c.scale(s,s);[G.group([(rrect(sg*150-34,-130,68,160,30),cl)],[(R4(sg*150-44,-90 if sg<0 else -50,30 if sg<0 else 90,180),cd)]) for sg in(-1,1)];c.restore()
def tasse(c,x,y,s=1.,cl='#F6F1E6',f=1):
    G=Pic(c,4.6);c.save();c.translate(x,y);c.scale(s*f,s);G.group([(tube([(16,-22),(32,-18),(30,-4),(14,-4)],[4.5,4.5,4.5,4.5]),cl)]);G.group([(blob([(-20,-30,0),(-18,-6),(-8,4),(8,4),(18,-6),(20,-30,0)]),cl)],[(blob([(-30,-34,0),(-10,-34),(-8,8,0),(-30,8,0)]),'#C9C2D8')]);G.group([(ell(0,-30,20,5),'#9A5A3A')],lw=3.6);c.restore()
if __name__=='__main__':
    def a(c):
        c.clear(col('#96604A'));V=[dict(),dict(e=1.,px=.8),dict(st=.9,lid=(.2,.2),px=-.8,mouth='zu'),dict(tuer=1.,licht=1,rauch=1.),dict(zug=190.,lid=(.3,.3),mouth='zu')]
        for i,v in enumerate(V): c.save();c.translate(200+370*i,520);c.scale(1.3,1.3);schnecke(c,v,5.,i*9);c.restore()
        c.save();c.translate(340,1040);c.scale(2.2,2.2);schnecke(c,dict(licht=1,gast=1,rauch=1.,e=.5),5.,20);c.restore()
        for i,(b,g) in enumerate(((.15,0.),(.5,.5),(1.,1.))): c.save();c.translate(860+300*i,1010);c.scale(.82,.82);schaffner(c,dict(bart=b,grau=g,lid=(.5,.5),mouth='runter',yaw=.6 if i<2 else 0.));c.restore()
        schal(c,[(1600,700),(1660,760),(1600,860),(1700,960),(1850,980)])
    A=[surf(1920,1080,f)[...,:3] for f in(a,lambda c:stube(c,0))];cv2.imwrite('/tmp/bus3.jpg',np.vstack([A[0],A[1]]),[1,90])
