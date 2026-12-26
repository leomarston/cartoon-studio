import numpy as np,sys
Z=np.load('/home/claude/ohr/lib.npz'); P,info,F,lab=Z['P'],Z['info'],Z['F'],list(Z['lab']); RT=(1.,.72,.52,1.35)
def find(want,no=(),n=10,mx=9.,mn=0.,att=9.,rt=None,only=None):
    s=sum(w*P[:,:,lab.index(l)] for l,w in want.items())-sum(w*P[:,:,lab.index(l)] for l,w in dict(no).items()); s=s*((info[:,0]<mx)&(info[:,0]>mn)&(info[:,2]<att))[:,None]
    if rt is not None: s=s*np.array([r in rt for r in RT])[None]
    if only: s=s*np.array([only in f for f in F])[:,None]
    o=np.argsort(-s.max(1))[:n]; return [(F[i],RT[int(s[i].argmax())],round(float(s[i].max()),2),round(float(info[i,0]),2),round(float(info[i,3]))) for i in o]
BAD={'Music':.6,'Drum machine':.8,'Heart sounds, heartbeat':.6,'Heart murmur':.5,'Speech':.5}
if __name__=='__main__':
    for nm,w,k in (('thud',{'Thump, thud':1.},{}),('smash',{'Smash, crash':1.,'Breaking':.4},{}),('slam',{'Slam':1.,'Bang':.6},{}),('boom',{'Boom':1.,'Explosion':.6},{}),('whoosh',{'Whoosh, swoosh, swish':1.},{}),('splash',{'Splash, splatter':1.,'Water':.2},{}),('squish',{'Squish':1.},{}),('pop',{'Cork pop' if 'Cork pop' in lab else 'Plop':1.,'Plop':.4},{}),('boing',{'Boing':1.},{}),('slap',{'Slap, smack':1.,'Whack, thwack':.4},{}),('flap',{'Flap':1.,'Bird flight, flapping wings':1.},{}),('glass',{'Shatter':1.,'Glass':.5},{}),('metal',{'Clang':1.},{}),('gulp',{'Gurgling':.4,'Chewing, mastication':.2,'Plop':.5},{}),('rumble',{'Rumble':1.,'Thunder':.3},{}),('step',{'Walk, footsteps':1.},{}),('crunch',{'Crunch':1.,'Biting':.6},{}),('burp',{'Burping, eructation':1.},{}),('sneeze',{'Sneeze':1.,'Cough':.2},{}),('scream',{'Screaming':1.},{}),('squeak',{'Squeak':1.},{}),('typew',{'Rattle':1.},{}),('hiss',{'Hiss':1.,'Steam':.5,'Spray':.5},{}),('rip',{'Tearing':1.},{}),('door',{'Door':1.},{}),('drip',{'Drip':1.},{}),('crowd',{'Crowd':1.,'Chatter':1.},{}),('cutlery',{'Cutlery, silverware':1.,'Dishes, pots, and pans':1.},{}),('pigeon',{'Pigeon, dove':1.,'Coo':1.},{}),('whip',{'Whip':1.},{}),('fart',{'Fart':1.},{}),('slidew',{'Whistle':1.},{}),('engine',{'Creak':1.},{})):
        print('##',nm); print('  '.join('%s@%s %.2f(%.1fs %d)'%q for q in find(w,{**BAD,**k})))
