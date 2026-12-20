// Exact lag correlations in the coefficient domain. No frequency loop.
int main(){
 init();setup();
 FILE*fp=fopen("phase.bin","rb");assert(fp);
 for(auto&row:ph){
  for(auto&block:row)for(auto&l:block)for(auto&z:l){U x;assert(fread(&x,8,1,fp)==1);z=root(x);}
  assert(!fseek(fp,156*6*8,SEEK_CUR));
 }
 fclose(fp);
 std::vector<Z> buf(offset[6]+M),a(2*M);
 int p=1;for(int i=0;i<188;i++)p=(p*365)%N; // 2^{-188}
 int id;
 while(scanf("%d",&id)==1){
  assert(id>=0&&id<ROWS);
  refine(ph[id][0],buf.data());
  for(int i=0;i<M;i++)if(i%3){
   Z z=buf[offset[6]+i];I d=n[1092+i%2187];
   a[i]=a[i+M]={I(T(z.x)*H/d),I(T(z.y)*H/d)};
  }
  Z g[N]={},f[N]={},b[N]={};
  dp(ph[id][2],-1,g);dp(ph[id][1],-1,f);
  Z val=eval(g,0);
  for(int i=0;i<N;i++)b[i*p%N]=f[i];
  static V corr[14][N],power[N];
  for(int l=0;l<N;l++){
   T re=0,im=0;
   for(int i=0;i<N;i++){
    Z x=b[i],y=b[(i+l)%N];
    re+=T(x.x)*y.x+T(x.y)*y.y;im+=T(x.x)*y.y-T(x.y)*y.x;
   }
   power[l]={re,im};
  }
  #pragma omp parallel for schedule(static)
  for(int j=0;j<14*N;j++){
   int l=j/N,k=j%N,dis=9*l+k*N;
   T re=0,im=0;
   for(int i=1;i<M;i+=3){
    Z x=a[i],y=a[i+dis],w=a[i+1],z=a[i+1+dis];
    re+=T(x.x)*y.x+T(x.y)*y.y+T(w.x)*z.x+T(w.y)*z.y;
    im+=T(x.x)*y.y-T(x.y)*y.x+T(w.x)*z.y-T(w.y)*z.x;
   }
   corr[l][k]={re,im};
  }
  assert(fwrite(&val,sizeof(Z),1,stdout)==1);
  assert(fwrite(power,sizeof(V),N,stdout)==N);
  assert(fwrite(corr,sizeof(V),14*N,stdout)==14*N);
  fflush(stdout);fprintf(stderr,"completed class %d\n",id);
 }
}
