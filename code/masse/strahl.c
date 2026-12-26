// strahl.c: a body made of volumes, seen through a lens. gives back who's where (id), what it's made of, how far, and which way it faces
// gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC strahl.c -o strahl.so -lm
#include <math.h>
#include <stdint.h>
#include <string.h>
typedef struct { float M[12]; float s[3]; float r; float r1,r2,h; float k; float sc[3]; float band,zig,ab0,ab1; int typ,grp,mat,mat2; float cut[4]; } P;   // M: world to local, 3x4
typedef struct { float x,y,z; } V;
static inline float cl(float a,float l,float h){return a<l?l:a>h?h:a;}
static inline V loc(const P*p,V w){V q={p->M[0]*w.x+p->M[1]*w.y+p->M[2]*w.z+p->M[3],p->M[4]*w.x+p->M[5]*w.y+p->M[6]*w.z+p->M[7],p->M[8]*w.x+p->M[9]*w.y+p->M[10]*w.z+p->M[11]};return q;}
static inline float prim(const P*p,V w){
  V q=loc(p,w);q.x/=p->sc[0];q.y/=p->sc[1];q.z/=p->sc[2];float d;
  if(p->typ==0){ // cone with round ends, along y
    float b=(p->r1-p->r2)/p->h,a=sqrtf(1-b*b),qx=sqrtf(q.x*q.x+q.z*q.z),k=-b*qx+a*q.y;
    if(k<0)d=sqrtf(qx*qx+q.y*q.y)-p->r1;else if(k>a*p->h)d=sqrtf(qx*qx+(q.y-p->h)*(q.y-p->h))-p->r2;else d=qx*a+q.y*b-p->r1;
  }else if(p->typ==1){ // egg
    float x=q.x/p->s[0],y=q.y/p->s[1],z=q.z/p->s[2],k0=sqrtf(x*x+y*y+z*z);x/=p->s[0];y/=p->s[1];z/=p->s[2];float k1=sqrtf(x*x+y*y+z*z);d=k0<1e-4f?-p->s[0]:k0*(k0-1)/k1;
  }else{ // box with rounded edges; r1 tapers x and z towards +y, r2 tapers x towards +z
    float t=cl(q.y/p->s[1]*.5f+.5f,0,1),u=cl(q.z/p->s[2]*.5f+.5f,0,1),f=1-p->r1*t,g=1-p->r2*u;
    float x=fabsf(q.x)-p->s[0]*f*g+p->r,y=fabsf(q.y)-p->s[1]*(1-p->h*u)+p->r,z=fabsf(q.z)-p->s[2]*f+p->r;
    float ax=x>0?x:0,ay=y>0?y:0,az=z>0?z:0,m=x>y?x:y;m=m>z?m:z;d=sqrtf(ax*ax+ay*ay+az*az)+(m<0?m:0)-p->r;d*=.86f;
  }
  float m=p->sc[0]<p->sc[1]?p->sc[0]:p->sc[1];m=m<p->sc[2]?m:p->sc[2];return d*m;
}
static float welt(const P*ps,const int*g0,const int*g1,const int*L,int nl,V w,int*bg,int*bp){
  float best=1e9f;
  for(int i=0;i<nl;i++){int g=L[i];float d=1e9f,dm=1e9f;int pm=g0[g];
    for(int j=g0[g];j<g1[g];j++){float e=prim(ps+j,w);if(e<dm){dm=e;pm=j;}float k=ps[j].k;if(j==g0[g]||k<=0)d=d<e?d:e;else{float h=cl(.5f+.5f*(d-e)/k,0,1);d=d+(e-d)*h-k*h*(1-h);}}
    if(d<best){best=d;*bg=g;*bp=pm;}}
  return best;
}
// cam: eye, right, up, forward (3 each), f. li: light. out: id, mat, t, n (3 floats)
void rendern(const P*ps,int np,const int*g0,const int*g1,const float*gb,int ng,const float*cam,const float*li,int W,int H,int32_t*id,uint8_t*mat,float*tz,float*no,uint8_t*hell,int schatten){
  V o={cam[0],cam[1],cam[2]};
  #pragma omp parallel for schedule(dynamic,8)
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){
    int i=y*W+x;float u=(x+.5f-W*.5f)/(H*.5f)/cam[12],v=(H*.5f-y-.5f)/(H*.5f)/cam[12];
    V d={cam[9]+u*cam[3]+v*cam[6],cam[10]+u*cam[4]+v*cam[7],cam[11]+u*cam[5]+v*cam[8]};float l=1/sqrtf(d.x*d.x+d.y*d.y+d.z*d.z);d.x*=l;d.y*=l;d.z*=l;
    int L[96],nl=0;float t0=1e9f,t1=0;
    for(int g=0;g<ng;g++){float cx=gb[4*g]-o.x,cy=gb[4*g+1]-o.y,cz=gb[4*g+2]-o.z,r=gb[4*g+3],b=cx*d.x+cy*d.y+cz*d.z,c=cx*cx+cy*cy+cz*cz-r*r,q=b*b-c;if(q<=0)continue;q=sqrtf(q);if(b+q<0.02f)continue;L[nl++]=g;float a=b-q;if(a<t0)t0=a;if(b+q>t1)t1=b+q;}
    id[i]=0;mat[i]=0;tz[i]=1e9f;hell[i]=0;if(!nl)continue;
    float t=t0>.02f?t0:.02f;int bg=0,bp=0,hit=0;
    for(int s=0;s<110&&t<t1;s++){V w={o.x+d.x*t,o.y+d.y*t,o.z+d.z*t};float e=welt(ps,g0,g1,L,nl,w,&bg,&bp);if(e<.0008f*t+.0004f){hit=1;break;}t+=e*.92f;}
    if(!hit)continue;
    V w={o.x+d.x*t,o.y+d.y*t,o.z+d.z*t};float e=.0025f;int a_,b_;
    float q1=welt(ps,g0,g1,L,nl,(V){w.x+e,w.y-e,w.z-e},&a_,&b_),q2=welt(ps,g0,g1,L,nl,(V){w.x-e,w.y-e,w.z+e},&a_,&b_),q3=welt(ps,g0,g1,L,nl,(V){w.x-e,w.y+e,w.z-e},&a_,&b_),q4=welt(ps,g0,g1,L,nl,(V){w.x+e,w.y+e,w.z+e},&a_,&b_);
    V n={q1-q2-q3+q4,-q1-q2+q3+q4,-q1+q2-q3+q4};float m=1/sqrtf(n.x*n.x+n.y*n.y+n.z*n.z+1e-12f);n.x*=m;n.y*=m;n.z*=m;
    const P*p=ps+bp;V q=loc(p,w);int bd=0;
    if(p->band>0){float an=atan2f(q.x,q.z)/6.2831853f;float yy=p->typ==0?q.y/p->h:q.y/p->s[1]*.5f+.5f;if(an>p->ab0&&an<p->ab1){float zz=fabsf(an*4-floorf(an*4)-.5f)*2;bd=1+(int)floorf(yy*p->band+p->zig*zz+8);}}
    int mm=p->mat;if(p->mat2>=0&&q.x*p->cut[0]+q.y*p->cut[1]+q.z*p->cut[2]>p->cut[3])mm=p->mat2;
    id[i]=(bg+1)*64+bd;mat[i]=mm+1;tz[i]=t;no[3*i]=n.x;no[3*i+1]=n.y;no[3*i+2]=n.z;
    float nl_=n.x*li[0]+n.y*li[1]+n.z*li[2];int h=nl_>li[3];
    if(h&&schatten){ // is something in front of the lamp
      int Ls[96],ns=0;V s0={w.x+n.x*.02f,w.y+n.y*.02f,w.z+n.z*.02f};float te=0;
      for(int g=0;g<ng;g++){float cx=gb[4*g]-s0.x,cy=gb[4*g+1]-s0.y,cz=gb[4*g+2]-s0.z,r=gb[4*g+3],b=cx*li[0]+cy*li[1]+cz*li[2],c=cx*cx+cy*cy+cz*cz-r*r,qq=b*b-c;if(qq<=0)continue;qq=sqrtf(qq);if(b+qq<0)continue;Ls[ns++]=g;if(b+qq>te)te=b+qq;}
      float ts=.01f;for(int s=0;s<40&&ts<te&&ns;s++){V z={s0.x+li[0]*ts,s0.y+li[1]*ts,s0.z+li[2]*ts};float e2=welt(ps,g0,g1,Ls,ns,z,&a_,&b_);if(e2<.003f){h=0;break;}ts+=e2>.012f?e2:.012f;}}
    hell[i]=h;
  }
}
