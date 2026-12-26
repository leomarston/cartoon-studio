"""makes /home/claude/show/sfx/ton/<name>_<nn>.flac: only recordings (or two on top of each other) that a listener would call by that name, all equally loud on a small loudspeaker"""
import sys; sys.path.insert(0,'/home/claude/ohr')
from opt import *
import os,json,itertools
O=B+'ton/'; os.makedirs(O,exist_ok=True); FL=list(FN); LEN={f:info[i,0] for i,f in enumerate(FL)}; REP={}
def ev(f,mn=.08,gap=.12,pre=.03,mx=3.):
    """the single happenings in a longer recording"""
    x,sr=sf.read(B+f,dtype='float32'); x=x.mean(1) if x.ndim>1 else x; x=np.interp(np.arange(0,len(x)-1,sr/SR),np.arange(len(x)),x); w=int(.01*SR); e=np.sqrt(np.add.reduceat(x*x,np.arange(0,len(x),w))/w); 
    if e.max()<1e-4: return []
    th=max(.07*e.max(),2.2*np.percentile(e[e>1e-5],15) if (e>1e-5).any() else 0); on=e>th; R=[]; i=0
    while i<len(on):
        if on[i]:
            j=i; q=0
            while j<len(on) and q<gap/.01: q=0 if on[j] else q+1; j+=1
            if (j-q-i)*.01>=mn: R.append((max(0,i*w-int(pre*SR)),min(len(x),(j-q)*w+int(.10*SR))))
            i=j
        i+=1
    out=[]
    for a,b in R:
        y=x[a:min(b,a+int(mx*SR))].copy(); q=min(len(y)//4,int(.05*SR)); y[-q:]*=np.linspace(1,0,q); out.append((y,a/SR))
    return out
def norm(y): y=np.asarray(y,np.float32); return y/(lv(y)+1e-6)*.16
def pick(name,want,bad,cands,n=8,pairs=0,seq=0,top=22,mn=.12):
    """cands: list of (label, samples)"""
    S=[]
    for l,y in cands:
        z=y
        if seq: z=np.zeros(int(SR*(seq*3+.4))+len(y),np.float32); [z.__setitem__(slice(int(i*seq*SR),int(i*seq*SR)+len(y)),z[int(i*seq*SR):int(i*seq*SR)+len(y)]+y) for i in range(4)]
        s,d=judge(z,want,bad); S.append((s,l,y))
    S.sort(key=lambda q:-q[0]); R=list(S)
    if pairs:
        for a,b in itertools.combinations(S[:top],2):
            if a[1].split('@')[0]==b[1].split('@')[0]: continue
            y=mix((a[2],0),(b[2],0)); s,d=judge(y,want,bad); R.append((s-.03,a[1]+' + '+b[1],y))
        R.sort(key=lambda q:-q[0])
    use={}; out=[]
    for s,l,y in R:
        k=[p.split('@')[0] for p in l.split(' + ')]
        if s<mn and len(out)>=3: break
        if any(use.get(p,0)>=(2 if pairs else 1) for p in k): continue
        for p in k: use[p]=use.get(p,0)+1
        out.append((s,l,y)); 
        if len(out)>=n: break
    for f in glob.glob(O+name+'_*.flac'): os.remove(f)
    for i,(s,l,y) in enumerate(out):
        y=norm(y); pk=np.abs(y).max(); y=np.tanh(y/.9)*.9 if pk>.9 else y; sf.write(O+'%s_%02d.flac'%(name,i+1),y,SR)
    REP[name]=[(round(float(s),2),l) for s,l,_ in out]; print('%-12s %d of %d: '%(name,len(out),len(cands))+'; '.join('%.2f %s'%(s,l.replace('first/gse_','').replace('.flac','').replace('.wav','')) for s,l,_ in out[:5]),flush=True)
def lib(rx,rates=(1.,),mx=3.): return [('%s@%s'%(f,r),ld(f,r)) for f in FL if re.search(rx,f) and LEN[f]<mx and LEN[f]>0 for r in rates]
def esc(cat,rates=(1.,),mx=3.,mn=.08,gap=.12):
    o=[]
    for f in sorted(glob.glob(B+'esc/'+cat+'_*.flac')):
        for y,t in ev(f[len(B):],mn,gap,mx=mx):
            for r in rates: z=y if r==1 else np.interp(np.arange(0,len(y)-1,r),np.arange(len(y)),y).astype(np.float32); o.append(('%s#%.2f@%s'%(f[len(B):],t,r),norm(z)))
    return o
G=dict(BAD)
def without(*k): return {a:b for a,b in G.items() if a not in k}
if __name__=='__main__':
    only=sys.argv[1:]; go=lambda n:not only or n in only
    IMP='thud|body_fall|inflatable|punch|metal_case|crash_wood|bookPlace|rubber_wobble_13|door_close|impactSoft|impactPlank|impactGeneric|impactPunch|wood_hitting|explosionCrunch|boom|metal_hatch'
    if go('thud'): pick('thud',{'Thump, thud':1.5,'Thunk':1,'Slam':.3,'Whack, thwack':.4,'Sound effect':.1},{**G,'Clang':.4,'Glass':.4},lib(IMP,(.85,.65,.5)),10,1)
    if go('boom'): pick('boom',{'Boom':1.5,'Explosion':.6,'Thump, thud':.8,'Thunk':.4,'Slam':.5,'Bang':.5,'Sound effect':.1},{**G,'Door':.4,'Glass':.4},lib(IMP+'|rumble',(.6,.42,.33))+esc('fireworks',(.6,.4),2.)+esc('thunderstorm',(1.,.7),3.),10,1,top=26)
    if go('hit'): pick('hit',{'Whack, thwack':1.5,'Thump, thud':.6,'Slap, smack':.4,'Sound effect':.15},{**G,'Clang':.4,'Typewriter':.3},lib('punch|inflatable|spatula|bat_hit|slap|thud|wood_hitting|impactPunch|whip|crunch_nut',(1.,.75,.55),1.2),12,1)
    if go('slap'): pick('slap',{'Slap, smack':1.3,'Whack, thwack':.3,'Sound effect':.05},without('Knock'),lib('slap|spatula|punch|snap_|pop_can|smack|wet_slap|crunch_nut',(1.,.72,.55),1.),10)
    if go('whoosh'): pick('whoosh',{'Whoosh, swoosh, swish':1.,'Whip':.2},{**G,'Bang':.4,'Slap, smack':.5,'Whack, thwack':.4,'Explosion':.4},lib('swoosh|whoosh|swish|cloth_mask|woosh',(1.,.72,.55,.42),2.),14)
    if go('scream'): pick('scream',{'Screaming':1.,'Yell':.2},{**G,'Groan':.3,'Crying, sobbing':.2},lib('scream',(1.,1.2,1.4),2.6),12)
    if go('sneeze'): pick('sneeze',{'Sneeze':1.},{'Speech':.6,'Cough':.2,'Laughter':.6},esc('sneezing',(1.,1.15),2.2),12)
    if go('laugh'): pick('laugh',{'Laughter':1.,'Chuckle, chortle':.4,'Giggle':.4},{'Speech':1.},esc('laughing',(1.15,),2.6),10)
    if go('cough'): pick('cough',{'Cough':1.},{'Speech':.6},esc('coughing',(1.,),1.5)+lib('cough'),8)
    if go('snore'): pick('snore',{'Snoring':1.},{'Speech':1.},esc('snoring',(1.,),3.),8)
    if go('gasp'): pick('gasp',{'Gasp':1.,'Breathing':.5,'Sigh':.2,'Pant':.2},{'Speech':1.,'Snoring':1.},esc('breathing',(1.,1.2),1.5)+lib('gasp|breath',(1.,1.2),3.),8,mn=.05)
    if go('step'): pick('step',{'Walk, footsteps':1.},without('Knock'),esc('footsteps',(1.,.85),.45,.04,.06)+lib('footstep|feet|step_',(1.,.8),.8),16,seq=.42)
    if go('smash'): pick('smash',{'Smash, crash':1.,'Breaking':.6,'Shatter':.2},{**G,'Glass':.7},lib('crashing|crash_wood|debris|smash|wood_break|chain|crash_metal|crash_bin',(1.,.72,.55),3.),10,1)
    if go('glass'): pick('glass',{'Shatter':1.,'Glass':.6,'Breaking':.3},G,esc('glass_breaking',(1.,),2.5)+lib('crash_glass',(1.,.85),3.),12)
    if go('splash'): pick('splash',{'Splash, splatter':1.5,'Slosh':.5,'Water':.4,'Liquid':.2},{**G,'Toilet flush':1.,'Sink (filling or washing)':.8,'Drip':.3},lib('splash|water_moving|object_dropped|water_splashing',(1.,.8,.62),3.3),12)
    if go('squish'): pick('squish',{'Squish':1.2,'Splash, splatter':.4,'Liquid':.15,'Sound effect':.05},{**G,'Speech':1.,'Chewing, mastication':.3},lib('squish|wet|slime|sipping|drinking|water_sounds|bubbles|object_dropped|mon_bite|jump',(1.,.72,.52),1.8),10)
    if go('gulp'): pick('gulp',{'Plop':.6,'Gurgling':.7,'Chewing, mastication':.3,'Liquid':.2,'Burping, eructation':.2},without('Knock'),lib('gulp|drop_00|swallow',(1.,.8,.65),1.)+esc('drinking_sipping',(1.,),.7),8)
    if go('burp'): pick('burp',{'Burping, eructation':1.},{'Speech':.5},lib('burp',(1.,.8,1.2),3.),6)
    if go('crunch'): pick('crunch',{'Crunch':1.,'Biting':.6,'Chewing, mastication':.3},G,lib('eat-|crunch|munch|bite|fudge_pop',(1.,.72,.55),2.),12)
    if go('flap'): pick('flap',{'Flap':1.,'Bird flight, flapping wings':1.},G,lib('flap|rubber_wobble|flag|paper|page|cloth|plastic|debris_12',(1.35,1.,.8),2.),12)
    if go('rumble'): pick('rumble',{'Rumble':1.5,'Thunder':.6,'Thunderstorm':.2,'Vehicle':.1},{**G,'Rain':.8,'Speech':1.},lib('rumble|rumbling|thunder|roar',(1.,.7,.5),9.)+esc('thunderstorm',(1.,.7),3.),8)
    if go('hiss'): pick('hiss',{'Hiss':1.,'Steam':1.,'Spray':.6},{**G,'Static':.4,'White noise':.4,'Rain':.6},lib('whoosh-|spray|steam|air_duster|balloon_let|metal_spinning_25|shower|fizz|hiss',(1.,.8,.6),4.5)+esc('can_opening',(1.,.7),2.),8)
    if go('clang'): pick('clang',{'Clang':1.,'Ding':.2},{**G,'Bell':.3,'Dishes, pots, and pans':.2},lib('clang|metal_hit_floor|metal_bonk|anvil|pan_|pipe|impactMetal|impactBell|metal_hit',(1.,.72,.55),4.),10)
    if go('door'): pick('door',{'Slam':1.,'Door':.6},{'Music':.5,'Drum machine':.7,'Speech':1.},lib('door|metal_hatch|thud_02',(1.,.8,.62),4.),8)
    if go('creak'): pick('creak',{'Creak':1.5,'Squeak':.7,'Door':.3},{'Speech':1.,'Bird':1.,'Music':.5,'Fart':.5},esc('door_wood_creaks',(1.,),2.5)+lib('creak|chair_squeak|squeak',(1.,.7),2.),10)
    if go('horn'): pick('horn',{'Vehicle horn, car horn, honking':1.,'Honk':.3,'Toot':.3},{'Speech':1.},esc('car_horn',(1.,),1.5),8)
    if go('siren'): pick('siren',{'Siren':1.,'Civil defense siren':.4},{'Speech':1.},esc('siren',(1.,),3.),5)
    if go('meow'): pick('meow',{'Meow':1.,'Cat':.5},{'Speech':1.},esc('cat',(1.,),2.),8)
    if go('bark'): pick('bark',{'Bark':1.,'Bow-wow':.4,'Dog':.3},{'Speech':1.},esc('dog',(1.,),1.2),8)
    if go('caw'): pick('caw',{'Crow':1.,'Caw':1.},{'Speech':1.},esc('crow',(1.,),1.5),8)
    if go('bird'): pick('bird',{'Chirp, tweet':1.,'Bird':.4},{'Speech':1.},esc('chirping_birds',(1.,),2.),8)
    if go('hen'): pick('hen',{'Cluck':1.,'Chicken, rooster':.4},{'Speech':1.},esc('hen',(1.,),2.),8)
    if go('pop'): pick('pop',{'Plop':1.,'Burst, pop':1.,'Sound effect':.1},G,lib('pop|cork|drop_|plop|bubbles-',(1.,.75,.55),.8),10)
    if go('boing'): pick('boing',{'Boing':1.},{},lib('boing|spring',(1.,.8),2.),8)
    if go('squeak'): pick('squeak',{'Squeak':1.},{'Speech':1.},lib('squeak|chew_toy',(1.,.8),1.),10)
    if go('drip'): pick('drip',{'Drip':1.,'Water':.2,'Plop':.3},G,esc('water_drops',(1.,),.5)+lib('drip|drop_in',(1.,),1.),8)
    p='/home/claude/ohr/ton.json'; A=json.load(open(p)) if os.path.exists(p) else {}; A.update(REP); json.dump(A,open(p,'w'),indent=0)
