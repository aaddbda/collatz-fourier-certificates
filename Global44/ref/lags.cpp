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

#ifndef COUNT
#define COUNT 40
#endif
#ifndef STEP
#define STEP 1
#endif
void row(Z *h,Sum*dest){
 for(int k=0;k<=COUNT;k++){
  int lag=(9*k*STEP)%729;T x=0,y=0;
  for(int i=0;i<729;i++)if(i%3){
   int j=i+lag;if(j>=729)j-=729;
   Z a=h[i],b=h[j];
   x+=T(a.x)*b.x+T(a.y)*b.y;y+=T(a.x)*b.y-T(a.y)*b.x;
  }
  dest[k].pair(x,y);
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
  static_assert(COUNT<=40); Sum s[729][COUNT+1]={};
  for(int t=0;t<729;t++){
   vals[t+1]=eval(f,t*mult%729);
   Z h[729]={};dp(ph[i][0],t,h);row(h,s[t]);
  }
  #pragma omp ordered
  {
   assert(fwrite(vals,sizeof(Z),730,stdout)==730);

   assert(fwrite(s,sizeof(Sum),(COUNT+1)*729,stdout)==(COUNT+1)*729);
  }
 }
}
