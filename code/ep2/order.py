"""the film, in order: which setups, how long. Everything else (sound, join, strips) reads it from here"""
import sys,re,os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'')
MODS=['title2','nail','knock','tight','shoes','pull','blink','rooms','homeward','wall','knot','knot2','slack','gifts','laugh']
def shots(m):
    p=D+m+'.py'
    if not os.path.exists(p): return []
    s=open(p).read();q=re.findall(r'^SHOTS=(\[.*\])$',s,re.M)[-1];return eval(q)
LIST=[(m,s,n) for m in MODS for s,n in shots(m)]
SH=[('black',8)]+[(s,n) for m,s,n in LIST]+[('black2',36)];MOD={s:m for m,s,n in LIST}
if __name__=='__main__': print(sum(n for _,n in SH),'frames',round(sum(n for _,n in SH)/24,1),'s',len(LIST),'setups')
