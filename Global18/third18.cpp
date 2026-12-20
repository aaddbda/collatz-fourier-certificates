#include <cassert>
#include <cstdio>
#include <cstdint>
#include <cstdlib>
#include <cmath>
#include <algorithm>
#include <vector>
#include <string>
using I=int64_t;using T=__int128_t;
constexpr I S=I(1)<<40,N=19683,H=729,M=N*H;
struct Z{I x,y;};
Z add(Z u,Z v){return {u.x+v.x,u.y+v.y};}
Z mul(Z u,Z v){return {I((T(u.x)*v.x-T(u.y)*v.y)>>40),I((T(u.x)*v.y+T(u.y)*v.x)>>40)};}
I norm(Z a){
 T r=T(a.x)*a.x+T(a.y)*a.y;
 I x=I(std::sqrt(double(r)));
 while(T(x)*x>r)--x;
 while(T(x+1)*(x+1)<=r)++x;
 assert(x>=0&&T(x)*x<=r&&r<T(x+1)*(x+1));
 return x;
}
Z roots[729],low[2187],high[6561],ph[188][6],last[N];
int shift[188][6],inv;
constexpr int st[]={0,3,12,39,120,363,1092,3279};
static int dst[188][1092],list[188][1092],len[188][7];
static I cnt[3279]={1};
void init(){
 I a=1;
 for(int l=0;l<156;l++)a=2*a%M;
 for(inv=1;inv<729&&inv*a%729!=1;inv++);
 assert(inv<729);
 for(int l=0,r=1;l<188;l++,r=r*2%2187,a=a*2%M){
  I s=a;
  for(int k=6;k>=1;k--,s=s*3%M){
   shift[l][k-1]=s;
   for(int j=st[k-1];j<st[k];j++){
    int i=st[k]+(3*(j-st[k-1])+r)%(st[k+1]-st[k]);
    dst[l][j]=i;
    if(cnt[j]){list[l][st[k-1]+len[l][k]++]=j;cnt[i]+=cnt[j];}
   }
  }
 }
 I sum=0;
 for(int j=0;j<3279;j++){
  if(j<1092)assert(cnt[j]<(1<<22));
  else{assert(cnt[j]<(1<<26));sum+=cnt[j];}
 }
 assert(sum==56574476596);
}
void dp(int t,Z* h){
 struct V{T x,y;};
 Z v[1092]={{S,0}}; V w[2187]={};
 for(int l=0;l<188;l++)for(int k=6;k>=1;k--){
  I d=I(t)*shift[l][k-1]%M;
  Z p=mul(ph[l][k-1],mul(low[d%2187],high[d/2187]));
  int a=st[k-1];
  for(int z=a;z<a+len[l][k];z++){
   int j=list[l][z],i=dst[l][j];Z f=mul(v[j],p);
   if(k==6){w[i-1092].x+=f.x;w[i-1092].y+=f.y;}
   else v[i]=add(v[i],f);
  }
 }
 for(int i=0;i<2187;i++)if(i%3){
  I d=cnt[i+1092];assert(d);
  h[i%729]=add(h[i%729],{I(w[i].x/d),I(w[i].y/d)});
 }
}
struct Hit{int h;I lo,hi;};
struct Report{
 I count[7]={},upper=0,visits=0,root=0;
 std::vector<Hit> hits;
};
I limit;
void branch(Z *a,int n,int dep,int pos,I gl,I gh,Report& out){
 I s=0;
 for(int i=0;i<n;i++)s+=norm(a[i])+1;
 I hi=(s+1457)/1458+128;
 assert(hi<=S+200);
 if(!dep)out.root=hi;
 ++out.visits;
 if(T(hi)*gh<=limit){
  out.upper=std::max(out.upper,I(T(hi)*gh));
  out.count[dep]+=n;return;
 }
 if(n==1){
  I lo=std::max(I(0),(s-1)/1458-128);
  out.hits.push_back({pos*inv%729,lo,hi});return;
 }
 const int m=n/3,q=729/n;Z tmp[243];
 for(int b=0;b<3;b++){
  for(int j=0;j<m;j++){
   Z x={};
   for(int r=j;r<n;r+=m)x=add(x,b?mul(a[r],roots[b*r*q%729]):a[r]);
   tmp[j]=x;
  }
  branch(tmp,m,dep+1,pos+b*q,gl,gh,out);
 }
}
// Independent dense scan: split inputs by residue instead of outputs.
void dense(Z* a,int n){
 if(n==1)return;
 Z b[729];
 int m=n/3;
 for(int r=0;r<3;r++){
  for(int j=0;j<m;j++)b[m*r+j]=a[r+3*j];
  dense(b+m*r,m);
 }
 for(int k=0;k<n;k++){
  Z x=b[k%m],y=mul(b[m+k%m],roots[k*(729/n)]),z=mul(b[2*m+k%m],roots[(2*k*(729/n))%729]);
  a[k]=add(add(x,y),z);
 }
}
int main(int argc,char**argv){
 assert(argc==3);
 limit=I(atoi(argv[2]))<<37;assert(limit>0);
 FILE*fp=fopen("work/thirdroots","rb");assert(fp);
 assert(fread(roots,sizeof(Z),729,fp)==729&&fread(low,sizeof(Z),2187,fp)==2187&&fread(high,sizeof(Z),6561,fp)==6561);fclose(fp);
 fp=fopen((std::string("work/")+argv[1]+".third").c_str(),"rb");assert(fp&&fread(ph,sizeof(Z),188*6,fp)==188*6);fclose(fp);
 fp=fopen((std::string(argv[1])+".last").c_str(),"rb");assert(fp&&fread(last,sizeof(Z),N,fp)==N);fclose(fp);
 init();
 std::vector<Report> out(N);
 #pragma omp parallel for schedule(dynamic,16)
 for(int t=0;t<N;t++){
  I g=norm(last[t]),gl=std::max(I(0),g-66),gh=g+67;Z a[729]={};
  dp(t,a);
  Report &o=out[t];
  #ifdef DENSE
  dense(a,729);
  for(int k=0;k<729;k++){
   I f=norm(a[k])/1458;
   I hi=f+129,lo=std::max(I(0),f-128);
   if(T(hi)*gh<=limit){o.count[6]++;o.upper=std::max(o.upper,I(T(hi)*gh));}
   else o.hits.push_back({k*inv%729,lo,hi});
  }
  #else
  branch(a,729,0,0,gl,gh,o);
  #endif
  I tot=o.hits.size();for(I k:o.count)tot+=k;assert(tot==729);
 }
 for(int t=0;t<N;t++){
   I g=norm(last[t]),gl=std::max(I(0),g-66),gh=g+67;
   Report &o=out[t];
  {
   printf("%d %ld %ld %ld %ld %ld",t,gl,gh,o.root,o.visits,o.upper);
   for(I k:o.count)printf(" %ld",k);
   for(auto r:o.hits)printf(" %d %ld %ld",r.h,r.lo,r.hi);
   puts("");
  }
 }
}
