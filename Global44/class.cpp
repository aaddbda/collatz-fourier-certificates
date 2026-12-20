// One refined label recursion for the 729 base points of each x.
#define main legacy
#define ROWS 670
#include "input/energy.cpp"
#undef main
#include "fft.inc"
#include <vector>
#include <cstring>
constexpr int N=729,M=N*N,H=4096,mdl[]={729,2187,6561,19683,59049,177147,531441};
static int offset[7],shift[188],mult=1;
static Z twist[M];
static void setup(){
 for(int k=1;k<=6;k++)offset[k]=offset[k-1]+mdl[k-1];
 std::vector<I> count(offset[6]+M);count[0]=1;
 long long ops=0;
 for(int l=0,r=1;l<188;l++,r=2*r%M){
  shift[l]=r;
  for(int k=6;k>=1;k--){
   int mo=mdl[k],to=r%mo;
   for(int i=0;i<mdl[k-1];i++,to+=3){
    if(to>=mo)to-=mo;
    I size=count[offset[k-1]+i];
    count[offset[k]+to]+=size;ops+=size>0;
   }
  }
 }
 for(int k=1;k<=6;k++){
  I m=0,total=0;
  for(int j=0;j<mdl[k];j++){I c=count[offset[k]+j];total+=c;m=std::max(m,c);}
  assert(m<(1LL<<22));
  fprintf(stderr,"level=%d labels=%d max_count=%lld words=%lld\n",k,mdl[k],m,total);
 }
 for(int k=0;k<2187;k++){
  I c=0;for(int i=k;i<M;i+=2187)c+=count[offset[6]+i];
  assert(c==n[1092+k]);
 }
 fprintf(stderr,"nonempty_transitions=%lld\n",ops);
 for(int i=0;i<532;i++)mult=2*mult%M;
 for(int i=0;i<M;i++)twist[i]=root(U((T(i)<<48)/M));
}
static void refine(P p,Z*buf){
 std::fill(buf,buf+offset[6]+M,Z{});buf[0]={S,0};
 for(int l=0;l<188;l++)for(int k=6;k>=1;k--){
  int mo=mdl[k],to=shift[l]%mo;Z phase=p[l][k-1];
  Z *v=buf+offset[k-1],*w=buf+offset[k];
  for(int i=0;i<mdl[k-1];i++,to+=3){
   if(to>=mo)to-=mo;
   if(!(v[i].x|v[i].y))continue;
   Z t=times(v[i],phase);
   w[to].x+=t.x;w[to].y+=t.y;
  }
 }
}
static void expand(Z *w,Z *h){
 for(int i=0;i<N;i++)if(i%3){
  Z y[N];
  for(int k=0;k<N;k++){
   int j=i+k*N;
   I d=n[1092+j%2187];
   y[k]={I(T(w[j].x)*H/d),I(T(w[j].y)*H/d)};
  }
  fft(y,N);
  for(int v=0;v<N;v++){
   int u=v*mult%M;
   Z a=times(y[u%N],twist[u*i%M]);
   h[v*N+i]={a.x/H,a.y/H};
  }
 }
}
static void corr(Z*h,V*out){
 for(int k=0;k<=13;k++){
  T a=0,b=0;
  for(int i=0;i<N;i++)if(i%3){
   Z x=h[i],y=h[(i+9*k)%N];
   a+=T(x.x)*y.x+T(x.y)*y.y;
   b+=T(x.x)*y.y-T(x.y)*y.x;
  }
  assert(a>-(T(1)<<77)&&a<(T(1)<<77)&&b>-(T(1)<<77)&&b<(T(1)<<77));
  out[k]={a,b};
 }
}
int main(){
 init();setup();
 FILE*fp=fopen("phase.bin","rb");assert(fp);
 for(auto&row:ph){
  for(auto&block:row)for(auto&l:block)for(auto&z:l){U x;assert(fread(&x,8,1,fp)==1);z=root(x);}
  assert(!fseek(fp,156*6*8,SEEK_CUR));
 }
 assert(fgetc(fp)==EOF);fclose(fp);
 int m=1;for(int l=0;l<344;l++)m=2*m%N;
 #pragma omp parallel
 {
  std::vector<Z> buf(offset[6]+M),h(M);
  std::vector<V> c(N*14);
  #pragma omp for ordered schedule(dynamic,1)
  for(int i=0;i<ROWS;i++){
   Z p[N]={},g[N]={},val[N+1];
   dp(ph[i][1],-1,p);dp(ph[i][2],-1,g);val[0]=eval(g,0);
   refine(ph[i][0],buf.data());expand(buf.data()+offset[6],h.data());
   for(int v=0;v<N;v++){
    val[v+1]=eval(p,v*m%N);
    corr(h.data()+v*N,c.data()+v*14);
   }
   #pragma omp ordered
   {
    assert(fwrite(val,sizeof(Z),730,stdout)==730);
    assert(fwrite(c.data(),sizeof(V),N*14,stdout)==N*14);
   }
  }
 }
}
