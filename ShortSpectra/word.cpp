#include <vector>
#include <cassert>
#include <cstdio>
#include <cstdint>
#include <algorithm>
#include <omp.h>
#include <cmath>
using I=long long; struct Z{double x,y;};struct PH{I x,y;};
void go(PH* phase,int block, Z* out){
 int n=block?2187:531441;
 std::vector<Z> v[7];std::vector<I> c[7];
 for(int i=0,m=n/729;i<=6;i++,m*=3){v[i].resize(m);c[i].resize(m);}
 v[0][0]={1.,0};c[0][0]=1;
 for(int e=0,r=1;e<188;e++,r=2*r%n)for(int i=std::min(6,e+1);i>0;i--){
  int m=c[i-1].size(),s=r%(3*m);auto p=phase[e*6+i-1];
  double a=p.x*0x1p-50,b=p.y*0x1p-50;
  for(int j=0;j<m;j++)if(c[i-1][j]){
   int k=3*j+s;if(k>=3*m)k-=3*m;
   auto w=v[i-1][j];v[i][k].x+=a*w.x-b*w.y;v[i][k].y+=b*w.x+a*w.y;
   c[i][k]+=c[i-1][j];
  }
 }
 I tot[2187]={},all=0;
 for(int i=0;i<n;i++){tot[i%2187]+=c[6][i];all+=c[6][i];}
 assert(all==56574476596LL);
 int mod=block?729:n,mul=1;
 for(int i=0;i<532-188*block;i++)mul=mul*2%mod;
 for(int i=0;i<n;i++)if(i%3){
  int t=I(i)*mul%mod;double w=1458.*tot[i%2187];assert(w>0);
  out[t].x+=v[6][i].x/w;out[t].y+=v[6][i].y/w;
 }
}
int main(int argc,char**argv){
 assert(argc==2);int n=atoi(argv[1]);assert(n>0&&n<=30);
 std::vector<PH> ph(n*2256);assert(fread(ph.data(),16,ph.size(),stdin)==ph.size()&&fgetc(stdin)==EOF);
 std::vector<Z> a(n*532170);double t=omp_get_wtime();
 #pragma omp parallel for schedule(dynamic,1)
 for(int j=0;j<2*n;j++)go(ph.data()+j*1128,j%2,a.data()+j/2*532170+j%2*531441);
 fprintf(stderr,"words %d seconds %.6f\n",n,omp_get_wtime()-t);
 assert(fwrite(a.data(),16,a.size(),stdout)==a.size());
}
