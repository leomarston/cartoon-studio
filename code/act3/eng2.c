// the life model: a posed figure made of smooth solids, seen through a real lens.
// gives, per pixel: distance, normal, which part, which material. The ink and paint is done elsewhere.
#include <math.h>
#include <string.h>
#include <stdlib.h>
#include <stdint.h>
typedef struct{ int32_t type,mat,mat2,obj,part,grp,op,pad; float k,L,r1,r2; float a[3]; float R[9]; float e[3]; float bc[3],br; } Prim; // R rows = local axes
#define MX 96
static inline float mn(float a,float b){return a<b?a:b;} static inline float mxf(float a,float b){return a>b?a:b;}
static inline float sd(const Prim*P,const float*p,float*ly){
  float x=p[0]-P->a[0],y=p[1]-P->a[1],z=p[2]-P->a[2]; const float*R=P->R;
  float u=R[0]*x+R[1]*y+R[2]*z,v=R[3]*x+R[4]*y+R[5]*z,w=R[6]*x+R[7]*y+R[8]*z; *ly=v;
  switch(P->type){
   case 0:{ // round cone along v, squashed across
     float ms=mn(1.f,mn(P->e[0],P->e[2])); u/=P->e[0]; w/=P->e[2]; float L=P->L,r1=P->r1,r2=P->r2; float q=sqrtf(u*u+w*w); float b=(r1-r2)/L; if(b>1)b=1; if(b<-1)b=-1; float a=sqrtf(1-b*b); float k=-b*q+a*v; float d; if(k<0)d=sqrtf(q*q+v*v)-r1; else if(k>a*L)d=sqrtf(q*q+(v-L)*(v-L))-r2; else d=q*a+v*b-r1; return d*ms; }
   case 1:{ const float*e=P->e; float a=u/e[0],b=v/e[1],c=w/e[2]; float k0=sqrtf(a*a+b*b+c*c); a/=e[0];b/=e[1];c/=e[2]; float k1=sqrtf(a*a+b*b+c*c); return k0*(k0-1.f)/(k1+1e-9f); }
   case 2:{ const float*e=P->e; float r=P->r1; float tp=1.f+P->r2*(v/e[1]); // r2 = taper across v
     float ex=e[0]*tp,ez=e[2]*(1.f+P->L*(v/e[1])); float a=fabsf(u)-ex+r,b=fabsf(v)-e[1]+r,c=fabsf(w)-ez+r; float A=mxf(a,0),B=mxf(b,0),C=mxf(c,0); return (sqrtf(A*A+B*B+C*C)+mn(mxf(a,mxf(b,c)),0)-r)*.92f; }
   case 3:{ // flat-ended cone (sleeves, hems), small rounding e[1]
     float ms=mn(1.f,mn(P->e[0],P->e[2])); u/=P->e[0]; w/=P->e[2]; float rd=P->e[1]; float h=P->L*.5f-rd,r1=P->r1-rd,r2=P->r2-rd; float qx=sqrtf(u*u+w*w),qy=v-P->L*.5f; float ca0=qx-mn(qx,qy<0?r1:r2),ca1=fabsf(qy)-h; float k2x=r2-r1,k2y=2*h; float t=((r2-qx)*k2x+(h-qy)*k2y)/(k2x*k2x+k2y*k2y); t=t<0?0:t>1?1:t; float cb0=qx-r2+k2x*t,cb1=qy-h+k2y*t; float s=(cb0<0&&ca1<0)?-1:1; return (s*sqrtf(mn(ca0*ca0+ca1*ca1,cb0*cb0+cb1*cb1))-rd)*ms; }
  } return 1e9f; }
static float map(const Prim*const*P,int n,const float*p,int*id){
  float best=1e9f; int bi=-1; int i=0; while(i<n){ int g=P[i]->grp; float d=1e9f,near=1e9f; int ni=-1; for(;i<n&&P[i]->grp==g;i++){ const Prim*q=P[i]; float k=q->k; float ax=p[0]-q->bc[0],ay=p[1]-q->bc[1],az=p[2]-q->bc[2]; float r2=ax*ax+ay*ay+az*az;
      if(q->op){ float m=q->br+k; if(r2>m*m) continue; } else { float m=mn(d,1e8f)+k; if(best<m) m=mxf(best,0); m=mxf(m,0)+q->br+k; if(r2>m*m&&(best<1e8f||d<1e8f)) continue; }   // too far to matter
      float ly; float x=sd(q,p,&ly); if(q->op){ float h; x=-x; if(k>0){ h=mxf(k-fabsf(d-x),0)/k; d=mxf(d,x)+h*h*k*.25f; } else d=mxf(d,x); if(x>-1e-3f&&x>=d-1e-3f&&q->mat>=0) ni=i; } else { if(x<near){near=x;ni=i;} if(k>0&&d<1e8f){ float h=mxf(k-fabsf(d-x),0)/k; d=mn(d,x)-h*h*k*.25f; } else d=mn(d,x); } } if(d<best&&ni>=0){best=d;bi=ni;} } if(id)*id=bi; return best; }
// cam: 0-2 pos, 3-5 right, 6-8 up, 9-11 forward, 12 = focal in pixels (0: parallel), 13 = pixels per unit when parallel, 14 cx, 15 cy, 16 near,17 far
int render(const Prim*PR,int N,const float*C,int W,int H,float*T,float*Nm,uint8_t*Mat,uint8_t*Obj,uint16_t*Part){
  const int TS=8; const float*o=C,*r=C+3,*u=C+6,*f=C+9; int per=C[12]>0;
  #pragma omp parallel for schedule(dynamic,2)
  for(int ty=0;ty<H;ty+=TS) for(int tx=0;tx<W;tx+=TS){
    const Prim*L[MX*4]; int n=0; float cx=tx+TS*.5f-C[14],cy=C[15]-(ty+TS*.5f); float tn=1e9f,tf=0;
    for(int i=0;i<N;i++){ const Prim*P=PR+i; float d[3]={P->bc[0]-o[0],P->bc[1]-o[1],P->bc[2]-o[2]}; float X=d[0]*r[0]+d[1]*r[1]+d[2]*r[2],Y=d[0]*u[0]+d[1]*u[1]+d[2]*u[2],Z=d[0]*f[0]+d[1]*f[1]+d[2]*f[2]; float R=P->br;
      if(per){ if(Z+R<C[16]) continue; float dx=cx/C[12],dy=cy/C[12],l=sqrtf(1+dx*dx+dy*dy); float pr=(X*dx+Y*dy+Z)/l; float px=X-dx/l*pr,py=Y-dy/l*pr,pz=Z-pr/l; float ds=sqrtf(px*px+py*py+pz*pz); float half=TS*.75f/C[12]*mxf(pr,0)+.001f; if(ds>R+half) continue; float a=pr-R,b=pr+R; if(a<tn)tn=a; if(b>tf)tf=b; }
      else { float s=C[13]; if(fabsf(X-cx/s)>R+TS*.5f/s||fabsf(Y-cy/s)>R+TS*.5f/s) continue; if(Z-R<tn)tn=Z-R; if(Z+R>tf)tf=Z+R; }
      if(n<MX*4) L[n++]=P; }
    if(tn<C[16])tn=C[16];
    if(n>2){ float key[MX*4]; int a=0; float md[3]; float l=per?sqrtf(1+cx*cx/(C[12]*C[12])+cy*cy/(C[12]*C[12])):1; for(int k=0;k<3;k++) md[k]=per?(f[k]+r[k]*cx/C[12]+u[k]*cy/C[12])/l:f[k];
      while(a<n){ int b=a,g=L[a]->grp; float m=1e9f; for(;b<n&&L[b]->grp==g;b++){ const Prim*P=L[b]; if(P->op) continue; float z=(P->bc[0]-o[0])*md[0]+(P->bc[1]-o[1])*md[1]+(P->bc[2]-o[2])*md[2]-P->br; if(z<m)m=z; } for(int k=a;k<b;k++)key[k]=m; a=b; }
      const Prim*S[MX*4]; float ks[MX*4]; int c=0; for(int q=0;q<n;){ int b=q; while(b<n&&L[b]->grp==L[q]->grp)b++; int ln=b-q; int pos=c; while(pos>0&&ks[pos-1]>key[q])pos--; memmove(S+pos+ln,S+pos,(c-pos)*sizeof(void*)); memmove(ks+pos+ln,ks+pos,(c-pos)*sizeof(float)); for(int k=0;k<ln;k++){S[pos+k]=L[q+k];ks[pos+k]=key[q];} c+=ln; q=b; } memcpy(L,S,n*sizeof(void*)); }
    if(n){ // one fat ray for the whole tile first: how far can everybody safely go?
      float O[3],D[3],lc=1; if(per){ lc=sqrtf(cx*cx+cy*cy+C[12]*C[12]); for(int k=0;k<3;k++){O[k]=o[k];D[k]=(r[k]*cx+u[k]*cy+f[k]*C[12])/lc;} } else for(int k=0;k<3;k++){O[k]=o[k]+(r[k]*cx+u[k]*cy)/C[13];D[k]=f[k];}
      float t=tn; for(int s=0;s<40;s++){ float cr=per?TS*.75f*t/C[12]:TS*.75f/C[13]; float p[3]={O[0]+D[0]*t,O[1]+D[1]*t,O[2]+D[2]*t}; float d=map(L,n,p,0)*.88f-cr; if(d<cr*.35f+.02f)break; t+=d; if(t>tf+cr)break; }
      if(t>tf){ n=0; } else tn=mxf(tn,t*(per?.9985f:1.f)-(per?.02f:.02f)); }
    for(int y=ty;y<ty+TS&&y<H;y++) for(int x=tx;x<tx+TS&&x<W;x++){ int ix=y*W+x; T[ix]=1e9f; Mat[ix]=0; Obj[ix]=0; Part[ix]=0; if(!n) continue;
      float a=x+.5f-C[14],b=C[15]-(y+.5f); float O[3],D[3]; if(per){ float l=sqrtf(a*a+b*b+C[12]*C[12]); for(int k=0;k<3;k++){O[k]=o[k];D[k]=(r[k]*a+u[k]*b+f[k]*C[12])/l;} } else for(int k=0;k<3;k++){O[k]=o[k]+(r[k]*a+u[k]*b)/C[13];D[k]=f[k];}
      float t=tn; int id=-1,hit=0; for(int s=0;s<90;s++){ float p[3]={O[0]+D[0]*t,O[1]+D[1]*t,O[2]+D[2]*t}; float d=map(L,n,p,&id); float eps=per?t*.35f/C[12]:.35f/C[13]; if(d<eps){hit=1;break;} t+=d*.95f; if(t>tf)break; }
      if(!hit||id<0) continue; float p[3]={O[0]+D[0]*t,O[1]+D[1]*t,O[2]+D[2]*t}; float h=.08f; static const float e[4][3]={{1,-1,-1},{-1,-1,1},{-1,1,-1},{1,1,1}}; float g[3]={0,0,0}; for(int j=0;j<4;j++){ float q[3]={p[0]+e[j][0]*h,p[1]+e[j][1]*h,p[2]+e[j][2]*h}; float d=map(L,n,q,0); for(int k=0;k<3;k++)g[k]+=e[j][k]*d; } float gl=1/sqrtf(g[0]*g[0]+g[1]*g[1]+g[2]*g[2]+1e-12f);
      T[ix]=t; for(int k=0;k<3;k++)Nm[ix*3+k]=g[k]*gl; const Prim*P=L[id]; int m=P->mat; if(P->type==3&&P->mat2){ float ly; sd(P,p,&ly); if(ly>P->L-P->e[1]*.6f-.05f) m=P->mat2; } Mat[ix]=m; Obj[ix]=P->obj; Part[ix]=P->part; } }
  return 0; }
// first hit along given rays (for things painted on the skin)
int cast(const Prim*PR,int N,const float*O,const float*D,int M,float tmax,float*T){ const Prim**L=malloc(sizeof(void*)*N); for(int i=0;i<N;i++)L[i]=PR+i; for(int j=0;j<M;j++){ float t=0; int ok=0; for(int s=0;s<80;s++){ float p[3]={O[j*3]+D[j*3]*t,O[j*3+1]+D[j*3+1]*t,O[j*3+2]+D[j*3+2]*t}; float d=map(L,N,p,0); if(d<.02f){ok=1;break;} t+=d*.95f; if(t>tmax)break; } T[j]=ok?t:-1; } free(L); return 0; }
int psize(void){return sizeof(Prim);}
