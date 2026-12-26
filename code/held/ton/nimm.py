"""the chosen takes, cut, a little faster where the shot is short, nothing else; and a mouth for every second picture"""
import sys;sys.path[:0]=['/home/claude/ohr','/home/claude/stimme']
from auswahl import *
import subprocess
OUT='/home/claude/test/demo/'
# line: take, tempo, tape (pitch and tempo together)
W=dict(L1=('0008',1.,1.04),L2=('9003',1.05,1.),L3=('9013',1.,1.),L4=('0107',1.02,1.09),L5=('0004',1.,1.),L6=('0003',1.05,1.),L7=('0108',1.,1.04),L8=('9106',1.,1.06),L9=('0006',1.,1.08),I1=('9007',1.05,1.),I2=('9002',1.,.93),I3=('9000',1.,1.),I4=('2101',1.,.98),I5=('2006',1.04,1.),V1=('0005',1.07,1.))
if __name__=='__main__':
    R={}
    for z,(k,te,ta) in W.items():
        subprocess.run(['ffmpeg','-v','error','-y','-i',f't2/s_{z}_{k}.wav','-af',f'aresample=48000:resampler=soxr,asetrate={round(48000*ta)},aresample=48000:resampler=soxr'+(f',atempo={te}' if te!=1 else ''),'-ac','1',OUT+z+'.wav'],check=True);x,sr=sf.read(OUT+z+'.wav',dtype='float32');x=x/abs(x).max()*.7;sf.write(OUT+z+'.wav',x,sr)
        F=int(np.ceil(len(x)/sr*24));M=[];e=np.sqrt(np.convolve(x*x,np.ones(1440)/1440,'same'));m=np.percentile(e,92)
        for i in range(0,F,2): a,c=int(i/24*sr),int((i+2)/24*sr);q=x[a:c];v=np.sqrt((q**2).mean()) if len(q) else 0;s=np.abs(np.fft.rfft(q*np.hanning(len(q)),4096)) if len(q)>50 else np.zeros(2049);fr=np.fft.rfftfreq(4096,1/sr);lo=s[(fr>300)&(fr<1000)].sum();mi=s[(fr>1200)&(fr<3200)].sum();M.append(0 if v<m*.2 else 4 if v<m*.75 and lo>mi*2.6 else 2 if v>m*.68 else 1)
        R[z]=dict(sek=round(len(x)/sr,3),bild=F,mund=M,hoert=hoer(np.pad(x,12000),sr))
    f=[OUT+z+'.wav' for z in W];a,b=wert(f),wert(f,'nisqa.tar')
    for z,n,c in zip(W,a,b): print(z,'%.2fs %d pictures natural %.2f clean %.2f'%(R[z]['sek'],R[z]['bild'],n,c),R[z]['hoert'],''.join(map(str,R[z]['mund'])))
    print('mean natural %.2f clean %.2f'%(np.mean(a),np.mean(b)));json.dump(R,open(OUT+'stimmen.json','w'))
