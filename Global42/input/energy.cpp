#ifndef ROWS
#define ROWS 1643
#endif
#include <cassert>
#include <cstdio>
#include <cstdint>
#include <algorithm>
#include <omp.h>
using I=long long;using T=__int128_t;using U=uint64_t;
constexpr I S=1LL<<40;
struct Z{I x,y;};
struct V{T x,y;};
constexpr int st[]={0,3,12,39,120,363,1092,3279};
static int dst[188][1092],list[188][1092],len[188][7];
static I n[3279]={1};
static Z roots[729],base[6][256],sh[729][188][6];
inline Z times(Z z,Z p){return {I((T(z.x)*p.x-T(z.y)*p.y)>>40),I((T(z.x)*p.y+T(z.y)*p.x)>>40)};}
Z root(U x){
 Z z=base[0][x>>40];
 for(int i=1;i<6;i++)z=times(z,base[i][(x>>(40-8*i))&255]);
 return z;
}
void init(){
 FILE*fp=fopen("roots.bin","rb");assert(fp);
 assert(fread(roots,sizeof(Z),729,fp)==729);assert(fread(base,sizeof(Z),1536,fp)==1536);fclose(fp);
 fp=fopen("shift.bin","rb");assert(fp);
 for(int l=0,r=1;l<188;l++,r=r*2%2187){
  for(int k=0;k<6;k++)for(int t=0;t<729;t++){
   U x;assert(fread(&x,sizeof(U),1,fp)==1);sh[t][l][k]=root(x);
  }
  for(int k=6;k>=1;k--)for(int j=st[k-1];j<st[k];j++){
   int i=st[k]+(3*(j-st[k-1])+r)%(st[k+1]-st[k]);
   dst[l][j]=i;
   if(n[j]){list[l][st[k-1]+len[l][k]++]=j;n[i]+=n[j];}
  }
 }
 fclose(fp);
 I cnt=0;
 for(int j=0;j<3279;j++){
  if(j<1092)assert(n[j]<(1<<22));
  else {assert(n[j]<(1<<26));cnt+=n[j];}
 }
 assert(cnt==56574476596);
}
using P=Z[188][6];
void dp(P ph,int t,Z* h){
 Z v[1092]={{S,0}};V w[2187]={};
 for(int l=0;l<188;l++)for(int k=6;k>=1;k--){
  Z p=ph[l][k-1];if(t>=0)p=times(p,sh[t][l][k-1]);
  int a=st[k-1];
  for(int z=a;z<a+len[l][k];z++){
   int j=list[l][z],i=dst[l][j];
   Z f=times(v[j],p);
   if(k==6){w[i-1092].x+=f.x;w[i-1092].y+=f.y;}
   else{v[i].x+=f.x;v[i].y+=f.y;}
  }
 }
 for(int i=0;i<2187;i++)if(i%3){
  I d=n[i+1092];assert(d);
  h[i%729].x+=w[i].x/d;h[i%729].y+=w[i].y/d;
 }
}
Z eval(Z*h,int t){
 I x=0,y=0;
 for(int i=0;i<729;i++)if(i%3){
  Z z=times(h[i],roots[t*i%729]);x+=z.x;y+=z.y;
 }
 return {x/1458,y/1458};
}
inline T sq(Z z){return T(z.x)*z.x+T(z.y)*z.y;}
struct Row{Z f;T power;};
static P ph[ROWS][3];
int main(int argc,char**argv){
 init();FILE*fp=fopen("phase.bin","rb");assert(fp);
 for(auto&row:ph){
  for(auto&block:row)for(auto&l:block)for(auto&z:l){
   U x;assert(fread(&x,8,1,fp)==1);z=root(x);
  }
  assert(!fseek(fp,156*6*8,SEEK_CUR));
 }
 fclose(fp);
 if(argc==2){
  int i,t;while(scanf("%d%d",&i,&t)==2){
   assert(i>=0&&i<ROWS&&t>=0&&t<729);
   Z h[729]={};dp(ph[i][0],t,h);
   for(int r=0;r<729;r++){
    Z z=eval(h,r);printf("%lld %lld\n",z.x,z.y);
   }
  }
  return 0;
 }
 fp=fopen("powers.bin","wb");assert(fp);
 int mult=1;for(int i=0;i<344;i++)mult=2*mult%729;
 #pragma omp parallel for ordered schedule(dynamic,1)
 for(int i=0;i<ROWS;i++){
  Z g[729]={},f[729]={};
  dp(ph[i][2],-1,g);dp(ph[i][1],-1,f);
  Z a=eval(g,0);
  Row out[729];
  for(int t=0;t<729;t++){
   Z h[729]={};dp(ph[i][0],t,h);
   T e=0;for(auto z:h)e+=sq(z);
   out[t]={eval(f,t*mult%729),e};
  }
  #pragma omp ordered
  {
   assert(fwrite(&a,sizeof(a),1,fp)==1);
   assert(fwrite(out,sizeof(Row),729,fp)==729);
   if(i%100==0){fprintf(stderr,"%d %.3f\n",i,omp_get_wtime());fflush(fp);}
  }
 }
 fclose(fp);
 return 0;
}
