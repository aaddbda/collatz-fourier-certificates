#include <vector>
#include <cstdint>
#include <cassert>
#include <cstdio>
#include <algorithm>
using I=int64_t; using T=__int128_t;
constexpr I S=I(1)<<40;
struct Z{I x,y;};
constexpr int N=19683;
struct C{T x,y;};
Z root[N];
C mult(C a,Z b){return {(a.x*b.x-a.y*b.y)>>40,(a.x*b.y+a.y*b.x)>>40};}
void fft(C* a,int n){
 if(n==1)return;
 int m=n/3;std::vector<C> b(n);
 for(int r=0;r<3;r++){
  for(int i=0;i<m;i++)b[r*m+i]=a[3*i+r];
  fft(&b[r*m],m);
 }
 for(int k=0;k<n;k++){
  C x=b[k%m],y=mult(b[m+k%m],root[k*(N/n)]),z=mult(b[2*m+k%m],root[(2*k*(N/n))%N]);
  a[k]={x.x+y.x+z.x,x.y+y.y+z.y};
 }
}
int main(){
 FILE *fp=fopen("work/twiddle","rb");assert(fp&&fread(root,sizeof(Z),N,fp)==N);fclose(fp);
 Z phase[156][7]={};
 for(int l=0;l<156;l++)for(int k=1;k<=6;k++){
   auto &p=phase[l][k];assert(fread(&p,sizeof(Z),1,stdin)==1);
 }
 std::vector<Z> v[7];std::vector<int> n[7];
 for(int k=0,m=59049;k<=6;k++,m*=3){v[k].resize(m);n[k].resize(m);}
 v[0][0].x=S;n[0][0]=1;
 #pragma omp parallel
 {
 for(int e=0,r=1;e<156;e++,r=(r*2)%43046721)
  for(int k=std::min(e+1,6);k>=1;k--){
    int m=v[k-1].size(),shift=r%(3*m);Z p=phase[e][k];
    #pragma omp for schedule(static)
    for(int j=0;j<m;j++)if(n[k-1][j]){
       int i=3*j+shift;if(i>=3*m)i-=3*m;
       n[k][i]+=n[k-1][j];assert(n[k][i]<1000000);
       Z z=v[k-1][j];
       v[k][i].x+=(T(z.x)*p.x-T(z.y)*p.y)>>40;
       v[k][i].y+=(T(z.y)*p.x+T(z.x)*p.y)>>40;
    }
  }
 }

 T p[19683]={},q[19683]={}; I sum=0;
 for(int i=0;i<43046721;i++)if(i%3){
    assert(n[6][i]>0);
    p[i%19683]+=v[6][i].x/n[6][i];q[i%19683]+=v[6][i].y/n[6][i];sum+=n[6][i];
 }
 assert(sum==18161699556LL);
 static C v0[N];
 for(int i=0;i<N;i++)v0[i]={p[i],q[i]};
 #ifdef DIRECT
 #pragma omp parallel for schedule(static)
 for(int i=0;i<N;i++){
  C z={};
  for(int j=0;j<N;j++)if(j%3){
   C v=mult({p[j],q[j]},root[(j*i)%N]);z.x+=v.x;z.y+=v.y;
  }
  v0[i]=z;
 }
 #else
 fft(v0,N);
 #endif
 for(int i=0;i<N;i++){
  Z z={I(v0[i].x/28697814),I(v0[i].y/28697814)};
  assert(fwrite(&z,sizeof(Z),1,stdout)==1);
 }
}
