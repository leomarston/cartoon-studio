"""kid_voice.py: Lennon, played like boys in cartoons mostly are: by a woman, a little higher. Several readings of each line; the liveliest that's still understood wins. Then the melody gets pushed: that's the acting"""
from casting import *
import pyworld as pw
from pedalboard import time_stretch,Pedalboard,HighpassFilter,HighShelfFilter,PeakFilter,Compressor,Distortion,Gain
from scipy.ndimage import gaussian_filter1d
V=9;TAPE=1.165;OUT='/home/claude/test/demo/'
# line: readings, tempo, push of the melody, drawn contour (time 0..1: semitones), how much of a shout
Z=dict(L1=(["Dude. You left your door open.","Dude... You left your door open.","Dude? You left, your door open."],1.10,1.25,((0,1.5),(.18,-2.5),(.34,-1.),(.6,1.5),(.8,2.),(1,-3.)),0.),
 L2=(["Lenin! The kid! And I'm turning up the heat!","Lenin! ... The Kid! ... And I'm turning up, the heat!","Lenin. The Kid! And I'm turning up the heat!"],1.22,1.3,((0,3.),(.2,1.),(.3,1.5),(.42,-.5),(.55,0.),(.82,3.5),(1,1.)),.6),
 L3=(["No no no! Wrong way! Wrong way!","No, no, no! Wrong way! WRONG way!"],1.12,1.3,((0,2.),(.3,2.),(.6,3.5),(1,5.)),.8),
 L4=(["Okay. Small. I can work with small!","Okay... small. I can work, with small!","O K. Small. I can work with small."],.98,1.25,((0,-1.),(.2,-1.5),(.4,-2.),(.55,0.),(.8,2.5),(1,1.5)),0.),
 L5=(["No way! He's got one too!","No WAY! He's got one, too!","No way! He's got one TOO?!"],1.06,1.35,((0,2.),(.25,4.),(.45,1.),(.8,3.5),(1,2.)),.5),
 L6=(["Come on! Come on!","Come ON! Come ON!","Come on, come on!"],1.0,1.3,((0,0.),(.45,1.),(.6,2.),(1,4.)),.8),
 L7=(["My turn.","My turn!","My. Turn."],.92,1.2,((0,1.5),(.5,0.),(1,-2.)),.2),
 L8=(["Sure! Just... chill.","Sure. Just, chill.","Sure! ... Just chill."],.90,1.25,((0,2.),(.3,1.),(.55,-1.),(.8,0.),(1,-3.)),0.),
 L9=(["Uh... keep the change?","Uhm, keep the change?","Uh. Keep the change?"],.96,1.3,((0,-1.),(.3,-1.),(.6,1.),(1,4.)),0.))
def glatt(x,sr):
    e=np.sqrt(np.convolve(x**2,np.ones(int(.02*sr))/int(.02*sr),'same'));q=np.where(e>e.max()*.03)[0];x=x[max(0,q[0]-int(.02*sr)):q[-1]+int(.10*sr)];e=np.sqrt(np.convolve(x**2,np.ones(int(.03*sr))/int(.03*sr),'same'));leer=e<e.max()*.03;o=[];i=0;M=int(.30*sr)
    while i<len(x):
        j=i
        while j<len(x) and leer[j]==leer[i]: j+=1
        o.append(x[i:j] if not leer[i] or j-i<M else np.concatenate([x[i:i+M//2],x[j-M//2:j]]));i=j
    return np.concatenate(o)
def spiel(x,sr,mehr,kontur,schrei):
    f,t=pw.harvest(x.astype(np.float64),sr,f0_floor=110,f0_ceil=620,frame_period=5.);v=f>0;c=np.zeros(len(f))
    if v.sum()>8: l=12*np.log2(np.where(v,f,1.));med=np.median(l[v]);d=np.interp(np.arange(len(f)),np.where(v)[0],l[v]-med);d=gaussian_filter1d(np.clip(d,-9,9),6);c=d*(mehr-1.)
    u=np.linspace(0,1,len(f));c=c+gaussian_filter1d(np.interp(u,[a for a,_ in kontur],[b for _,b in kontur]),8);s=np.interp(np.arange(len(x)),np.arange(len(f))*.005*sr,np.clip(c,-6,8));y=time_stretch(np.asfortranarray(x[None].astype(np.float32)),sr,stretch_factor=np.ones(len(x)),pitch_shift_in_semitones=s,preserve_formants=True,high_quality=True)[0][:len(x)]
    if schrei: y=y+schrei*.5*Pedalboard([HighpassFilter(500),Gain(6),Distortion(16*schrei),HighpassFilter(700),Gain(-15)])(y,sr)
    y=Pedalboard([HighpassFilter(110),PeakFilter(300,-2,.8),PeakFilter(2900,3+2*schrei,.8),HighShelfFilter(7000,2.5),Compressor(-24,3.2,3,80)])(y,sr);return y/np.abs(y).max()*.7
if __name__=='__main__':
    t=kokoro();R=json.load(open(OUT+'stimmen.json'))
    for z,(T,tempo,mehr,kon,schrei) in Z.items():
        if len(sys.argv)>1 and z not in sys.argv[1:]: continue
        B=[]
        for s in T:
            for sp in(1.,.94):
                a=t.generate(s,sid=V,speed=tempo*sp);x=np.array(a.samples,np.float32);sr=a.sample_rate;n=int(len(x)/TAPE);x=np.interp(np.arange(n)*TAPE,np.arange(len(x)),x).astype(np.float32);x=glatt(x,sr);x=np.interp(np.arange(int(len(x)*48000/sr))*sr/48000,np.arange(len(x)),x).astype(np.float32);y=spiel(x,48000,mehr,kon,schrei);h=hoer(np.pad(y,12000),48000);w=re.sub(r"it's lennon|i'm lennon",'lennon',s.lower()).replace('lenin','lennon');h=re.sub('lenin|lenon|lenan|lenen','lennon',h.lower());e=fehler({'L4':'okay small i can work with small','L9':'uh keep the change','L1':'dude you left your door open'}.get(z,s),h);m=melodie(y,48000);B.append((round(e,2),-m[1],m,h,s,y))
        B.sort(key=lambda q:(q[0]>.17,q[0]>.0,q[1]));e,_,m,h,s,y=B[0];sf.write(OUT+z+'.wav',y,48000)
        F=int(np.ceil(len(y)/48000*24));M=[];en=np.sqrt(np.convolve(y**2,np.ones(1440)/1440,'same'));mm=np.percentile(en,92)
        for i in range(0,F,2): a_,c=int(i/24*48000),int((i+2)/24*48000);q=y[a_:c];v=np.sqrt((q**2).mean()) if len(q) else 0;sp_=np.abs(np.fft.rfft(q*np.hanning(len(q)),4096)) if len(q)>50 else np.zeros(2049);fr=np.fft.rfftfreq(4096,1/48000);lo=sp_[(fr>300)&(fr<1000)].sum();mi=sp_[(fr>1200)&(fr<3200)].sum();M.append(0 if v<mm*.2 else 4 if v<mm*.75 and lo>mi*2.6 else 2 if v>mm*.68 else 1)
        R[z]=dict(sek=round(len(y)/48000,3),bild=F,mund=M,hoert=h);print(z,'%.2fs (%d pictures) f0 %.0f std %.1f range %.1f'%(len(y)/48000,F,*m),'|',s,'|',h,flush=True)
    json.dump(R,open(OUT+'stimmen.json','w'))
