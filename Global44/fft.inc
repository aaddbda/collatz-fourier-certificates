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
