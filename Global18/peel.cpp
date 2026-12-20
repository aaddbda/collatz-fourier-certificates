#define ROWS 670
#define main kernel
#include "energy.cpp"
#undef main
void fft(Z *v,int n){
 if(n==1)return;
 int m=n/3; Z tmp[729];
 for(int r=0;r<3;r++){
  for(int i=0;i<m;i++)tmp[r*m+i]=v[3*i+r];
  fft(tmp+r*m,m);
 }
 for(int k=0;k<n;k++){
  Z a=tmp[k%m],b=times(tmp[m+k%m],roots[k*(729/n)]),c=times(tmp[2*m+k%m],roots[(2*k*(729/n))%729]);
  v[k]={a.x+b.x+c.x,a.y+b.y+c.y};
 }
}
int main(){
 init();
 FILE *fp=fopen("phase.bin","rb");assert(fp);
 for(auto &row:ph){
  for(auto&l:row[0])for(auto&z:l){U x;assert(fread(&x,8,1,fp)==1);z=root(x);}
  assert(!fseek(fp,(188+188+156)*6*8,SEEK_CUR));
 }
 fclose(fp);
 int count[ROWS];
 for(int& x:count)x=243;
 #ifdef LIMITED
 for(int& x:count){assert(scanf("%d",&x)==1 && x>=0 && x<=243);}
 #endif
 int a[ROWS][243];
 for(auto& row:a)for(int& t:row){assert(scanf("%d",&t)==1 && 0<=t && t<729);}
 #pragma omp parallel for schedule(dynamic,1) ordered
 for(int i=0;i<ROWS;i++){
  T v[243];
  for(int j=0;j<count[i];j++){
   Z h[729]={};dp(ph[i][0],a[i][j],h);
   fft(h,729);
   T s=0;
   for(auto z:h){
    T r=sq({z.x/1458,z.y/1458});
    assert(r<(T(1)<<62));
    assert(s<=(T(1)<<126)-r*r);
    s+=r*r;
   }
   v[j]=s;
  }
  #pragma omp ordered
  {assert(fwrite(v,sizeof(T),count[i],stdout)==size_t(count[i]));}
 }
}
