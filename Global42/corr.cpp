// No first-block lift FFT. Exact integer correlations at lags divisible by 3.
// Compile -DONLY81 for the isolated 40-lag experiment.
#define main other
#define ROWS 670
#include "input/energy.cpp"
#undef main
using Wide=__uint128_t;
struct Sum {
 Wide lo=0,hi=0;
 void add(T x){
  assert(x>-(T(1)<<77)&&x<(T(1)<<77));
  Wide a=x<0?-x:x;
  Wide h=a>>64,l=U(a),p=2*h*l;
  Wide t=l*l+(p<<64);
  hi+=h*h+(p>>64)+(t<l*l);
  lo+=t;hi+=lo<t;
 }
 void pair(T x,T y){add(x);add(y);}
};
static_assert(sizeof(Sum)==32);
void row(Z *h,Sum*dest){
 T E[3]={};
 for(int i=0;i<729;i++)E[i%3]+=sq(h[i]);
 assert(!E[0]);
 for(int k=0;k<=121;k++){
#ifdef ONLY81
  if(k%3)continue;
#endif
  T ax=0,ay=0,bx=0,by=0;
  if(k==0){ax=E[1];bx=E[2];}
  else for(int i=1;i<729;i+=3){
   int j=i+3*k;if(j>=729)j-=729;
   Z u=h[i],v=h[j];
   ax+=T(u.x)*v.x+T(u.y)*v.y;ay+=T(u.x)*v.y-T(u.y)*v.x;
   u=h[i+1];v=h[j+1];
   bx+=T(u.x)*v.x+T(u.y)*v.y;by+=T(u.x)*v.y-T(u.y)*v.x;
  }
  T a=ax+bx,b=ay+by;
  if(k==0)dest[0].add(a);
  else if(k%9==0)dest[1].pair(a,b);
  else if(k%3==0)dest[2].pair(a,b);
#ifndef ONLY81
  else dest[3].pair(a,b);
  if(k==0)dest[4].add(ax-bx);
  else dest[5].pair(ax-bx,ay-by);
#endif
 }
}
int main(){
 init();FILE *fp=fopen("phase.bin","rb");assert(fp);
 for(auto&row:ph){
  for(auto&block:row)for(auto&l:block)for(auto&z:l){U x;assert(fread(&x,8,1,fp)==1);z=root(x);}
  assert(!fseek(fp,156*6*8,SEEK_CUR));
 }
 assert(fgetc(fp)==EOF);fclose(fp);
 int mult=1;for(int i=0;i<344;i++)mult=2*mult%729;
 #pragma omp parallel for ordered schedule(dynamic,1)
 for(int i=0;i<ROWS;i++){
  Z f[729]={},g[729]={},vals[730]={};dp(ph[i][1],-1,f);dp(ph[i][2],-1,g);vals[0]=eval(g,0);
  Sum s[729][6]={};
  for(int t=0;t<729;t++){
   vals[t+1]=eval(f,t*mult%729);
   Z h[729]={};dp(ph[i][0],t,h);row(h,s[t]);
  }
  #pragma omp ordered
  {
   assert(fwrite(vals,sizeof(Z),730,stdout)==730);
#ifdef ONLY81
   for(auto &r:s)assert(fwrite(r,sizeof(Sum),3,stdout)==3);
#else
   assert(fwrite(s,sizeof(Sum),6*729,stdout)==6*729);
#endif
  }
 }
}
