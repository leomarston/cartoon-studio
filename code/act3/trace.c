// cut a map of labels into shared edges: every edge between two areas is found once, so both sides stay glued together when it is redrawn
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
// L: h x w labels (0 = nothing), padded inside. out: pts (x,y) int16 pairs, arc: start,len,left,right,node0,node1,closed
static inline int lab(const uint16_t*L,int w,int h,int x,int y){return (x<0||y<0||x>=w||y>=h)?0:L[(size_t)y*w+x];}
int trace(const uint16_t*L,int w,int h,int16_t*P,int maxp,int32_t*A,int maxa){
  int cw=w+1,ch=h+1; // corner grid. edge flags: bit0 = edge to the right of this corner (between pixel above and below), bit1 = edge downwards (between left and right pixel)
  uint8_t*E=calloc((size_t)cw*ch,1); 
  for(int y=0;y<ch;y++)for(int x=0;x<cw;x++){ int a=lab(L,w,h,x,y),b=lab(L,w,h,x,y-1),c=lab(L,w,h,x-1,y); uint8_t f=0; if(x<w&&a!=b)f|=1; if(y<h&&a!=c)f|=2; E[(size_t)y*cw+x]=f; }
  #define ER(x,y) ((x)>=0&&(x)<cw&&(y)>=0&&(y)<ch&&(E[(size_t)(y)*cw+(x)]&1))
  #define ED(x,y) ((x)>=0&&(x)<cw&&(y)>=0&&(y)<ch&&(E[(size_t)(y)*cw+(x)]&2))
  #define DEG(x,y) (ER(x,y)+ED(x,y)+ER((x)-1,y)+ED(x,(y)-1))
  static const int dx[4]={1,0,-1,0},dy[4]={0,1,0,-1}; int np=0,na=0;
  for(int pass=0;pass<2;pass++) for(int y0=0;y0<ch;y0++)for(int x0=0;x0<cw;x0++){
    int deg0; { uint8_t f=E[(size_t)y0*cw+x0]; if(!f&&!(x0&&(E[(size_t)y0*cw+x0-1]&1))&&!(y0&&(E[(size_t)(y0-1)*cw+x0]&2))) continue; }
    // node test uses the original map (edges get eaten)
    int a=lab(L,w,h,x0-1,y0-1),b=lab(L,w,h,x0,y0-1),c=lab(L,w,h,x0-1,y0),d=lab(L,w,h,x0,y0); deg0=(a!=b)+(c!=d)+(a!=c)+(b!=d); if(pass==0&&deg0<3) continue;
    for(int dir=0;dir<4;dir++){ int has=dir==0?ER(x0,y0):dir==1?ED(x0,y0):dir==2?ER(x0-1,y0):ED(x0,y0-1); if(!has) continue; if(na>=maxa) goto done;
      int x=x0,y=y0,di=dir,st=np,closed=0; int l,r; // left / right of travel (screen coords, y down)
      if(di==0){l=lab(L,w,h,x,y-1);r=lab(L,w,h,x,y);} else if(di==1){l=lab(L,w,h,x,y);r=lab(L,w,h,x-1,y);} else if(di==2){l=lab(L,w,h,x-1,y);r=lab(L,w,h,x-1,y-1);} else {l=lab(L,w,h,x-1,y-1);r=lab(L,w,h,x,y-1);}
      if(np+2>=maxp) goto done; P[np*2]=x;P[np*2+1]=y;np++;
      for(;;){ if(di==0)E[(size_t)y*cw+x]&=~1; else if(di==1)E[(size_t)y*cw+x]&=~2; else if(di==2)E[(size_t)y*cw+x-1]&=~1; else E[(size_t)(y-1)*cw+x]&=~2;
        x+=dx[di];y+=dy[di]; if(np+2>=maxp) goto done; P[np*2]=x;P[np*2+1]=y;np++;
        if(x==x0&&y==y0){closed=1;break;}
        int a1=lab(L,w,h,x-1,y-1),b1=lab(L,w,h,x,y-1),c1=lab(L,w,h,x-1,y),d1=lab(L,w,h,x,y); int dg=(a1!=b1)+(c1!=d1)+(a1!=c1)+(b1!=d1); if(dg>=3) break;
        int nd=-1; for(int k=0;k<4;k++){ if(k==((di+2)&3)) continue; int hs=k==0?ER(x,y):k==1?ED(x,y):k==2?ER(x-1,y):ED(x,y-1); if(hs){nd=k;break;} } if(nd<0) break; di=nd; }
      int32_t*q=A+na*7; q[0]=st;q[1]=np-st;q[2]=l;q[3]=r;q[4]=y0*cw+x0;q[5]=y*cw+x;q[6]=closed; na++; } }
  done: free(E); return na; }
