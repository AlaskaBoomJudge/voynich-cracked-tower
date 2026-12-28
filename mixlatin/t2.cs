// Test 2: hidden subset of common words. In: text file (see run.py write2). Out: numbers.
using System;using System.IO;using System.Linq;using System.Globalization;using System.Collections.Generic;
class T2{
 const int MAXD=25; static int K;
 static int Pairs(int[] ty,int[] pg,int[] use,bool[] R,int[] A,int[] B,int[] D,int[] P,int[] L){ // near pairs lag 1, far pairs lag 3 and 5 of the reading that skips the filler
  int[] rt=new int[8];int[] rp=new int[8];int c=0,m=0,cp=-1;
  foreach(int t in use){ if(pg[t]!=cp){cp=pg[t];c=0;} int x=ty[t]; if(x<0||!R[x])continue;
   for(int g=1;g<=5;g+=2){ if(c<g)break; int j=(c-g)&7; int d=t-rp[j]; if(d>MAXD*g)break; A[m]=rt[j];B[m]=x;D[m]=d;P[m]=t;L[m]=g;m++; }
   rt[c&7]=x;rp[c&7]=t;c++; } return m; }
 static double[] W(int[] A,int[] B,int[] L,int m,Func<int,bool> ok){ var n=new double[K*K];var f=new double[K*K];double N=0,F=0;
  for(int i=0;i<m;i++){ if(!ok(i))continue; int q=A[i]*K+B[i]; if(L[i]==1){n[q]++;N++;}else{f[q]++;F++;} }
  double s=F>0?N/F:1; for(int q=0;q<n.Length;q++) n[q]=(n[q]==0&&f[q]==0)?0:Math.Log((n[q]+1)/(f[q]*s+1)); return n; }
 static double J(int[] ty,int[] pg,int[] sh,int[] use,bool[] R,int[] A,int[] B,int[] D,int[] P,int[] L,double[][] n,double[][] f){
  int m=Pairs(ty,pg,use,R,A,B,D,P,L); double[] N=new double[2],F=new double[2];
  for(int i=0;i<m;i++){int h=sh[P[i]]&1,q=A[i]*K+B[i]; if(L[i]==1){n[h][q]++;N[h]++;}else{f[h][q]++;F[h]++;}}
  double S=0,V=0,s0=F[0]>0?N[0]/F[0]:1,s1=F[1]>0?N[1]/F[1]:1;
  for(int i=0;i<m;i++){int h=sh[P[i]]&1,o=1-h,q=A[i]*K+B[i];double so=o==0?s0:s1,x=lg[(int)Math.Min(4000,8*n[o][q])]-Lg(f[o][q]*so); double wt=L[i]==1?1:-(h==0?s0:s1); S+=wt*x;V+=Math.Abs(wt)*x*x;}
  for(int i=0;i<m;i++){int h=sh[P[i]]&1,q=A[i]*K+B[i];n[h][q]=0;f[h][q]=0;}
  return N[0]+N[1]<200?-99:S/Math.Sqrt(V+1); }
 static double[] lg=Enumerable.Range(0,4001).Select(i=>Math.Log(i/8.0+1)).ToArray();
 static double Lg(double v){double y=v*8;int i=(int)y;return i>=4000?lg[4000]:lg[i]+(y-i)*(lg[i+1]-lg[i]);}
 static bool[] Learn(int[] ty,int[] pg,int[] sh,int[] use,Random r,int starts,out double best){ int n=ty.Length; use=use.Where(t=>ty[t]>=0).ToArray(); var A=new int[n*5];var B=new int[n*5];var D=new int[n*5];var P=new int[n*5];var L=new int[n*5]; double[][] a={new double[K*K],new double[K*K]},f={new double[K*K],new double[K*K]}; bool[] bR=null;best=-1e9;
  for(int s=0;s<starts;s++){ var R=new bool[K];for(int i=0;i<K;i++)R[i]=r.NextDouble()<.5; double c=J(ty,pg,sh,use,R,A,B,D,P,L,a,f);
   for(int k=0;k<4;k++){bool ch=false;foreach(int i in Enumerable.Range(0,K).OrderBy(_=>r.Next()).ToArray()){R[i]=!R[i];double x=J(ty,pg,sh,use,R,A,B,D,P,L,a,f);if(x>c+1e-9){c=x;ch=true;}else R[i]=!R[i];}if(!ch)break;}
   if(c>best){best=c;bR=R;} } return bR; }
 static bool[] Anneal(int[] ty,int[] pg,int[] sh,int[] use,Random r,double p0,int sweeps,double T0,out double best){ int n=ty.Length; use=use.Where(t=>ty[t]>=0).ToArray(); var A=new int[n*5];var B=new int[n*5];var D=new int[n*5];var P=new int[n*5];var L=new int[n*5]; double[][] a={new double[K*K],new double[K*K]},f={new double[K*K],new double[K*K]};
  var R=new bool[K];for(int i=0;i<K;i++)R[i]=r.NextDouble()<p0; double c=J(ty,pg,sh,use,R,A,B,D,P,L,a,f);
  for(int k=0;k<sweeps+3;k++){ double T=k>=sweeps?1e-9:T0*(1-(double)k/sweeps); bool ch=false; foreach(int i in Enumerable.Range(0,K).OrderBy(_=>r.Next()).ToArray()){R[i]=!R[i];double x=J(ty,pg,sh,use,R,A,B,D,P,L,a,f);if(x>c||r.NextDouble()<Math.Exp((x-c)/T)){c=x;ch=true;}else R[i]=!R[i];} if(k>=sweeps&&!ch)break; }
  best=c; return R; }
 static int[] Shuf(int[] ty,int[][] G,Random r){var o=(int[])ty.Clone();foreach(var g in G){for(int i=g.Length-1;i>0;i--){int j=r.Next(i+1);int x=o[g[i]];o[g[i]]=o[g[j]];o[g[j]]=x;}}return o;}
 static double[] Score(int[] ty,int[] pg,int[] sh,int[] te,bool[] R,double[] w,double sc,double[] per,int[] A,int[] B,int[] D,int[] P,int[] L){ int m=Pairs(ty,pg,te,R,A,B,D,P,L);double s=0,s2=0; // all pairs; only pairs with something skipped
  for(int i=0;i<m;i++){double x=w[A[i]*K+B[i]]*(L[i]==1?1:-sc);s+=x;if(D[i]>L[i])s2+=x;if(per!=null)per[sh[P[i]]]+=x;}return new[]{s,s2};}
 static void Main(string[] a){ var ic=CultureInfo.InvariantCulture; var X=File.ReadAllLines(a[0]).Select(l=>l.Split(' ').Select(int.Parse).ToArray()).ToArray(); K=X[0][0];int nS=X[0][1],nL=X[0][2],starts=X[0][3],seed=X[0][4]; int[] ty=X[1],pg=X[2],sh=X[3],gr=X[4]; int n=ty.Length,ns=sh.Max()+1; var r=new Random(seed);
  var G=Enumerable.Range(0,n).GroupBy(i=>gr[i]).Select(g=>g.ToArray()).Where(g=>g.Length>1).ToArray(); var SH=Enumerable.Range(0,nS).Select(_=>Shuf(ty,G,r)).ToArray(); var LS=Enumerable.Range(0,nL).Select(_=>Shuf(ty,G,r)).ToArray();
  int[] A=new int[n*5],B=new int[n*5],D=new int[n*5],P=new int[n*5],L=new int[n*5]; var o=Console.Out;
  for(int k=5;k<X.Length;k++) for(int d=0;d<2;d++){ int kk=k,dd=d; var trA=Enumerable.Range(0,n).Where(i=>X[kk][sh[i]]==dd).ToArray(); var te=Enumerable.Range(0,n).Where(i=>X[kk][sh[i]]!=dd).ToArray();
   for(int q=0;q<=nL;q++){ double best; int[] tq=q==0?ty:LS[q-1]; var tr=trA; var R=starts>0?Learn(tq,pg,sh,tr,r,starts,out best):Anneal(tq,pg,sh,tr,r,.3,-starts,.15,out best); int m=Pairs(ty,pg,tr,R,A,B,D,P,L); var w=W(A,B,L,m,i=>true); double nn=0,ff=0;m=Pairs(ty,pg,te,R,A,B,D,P,L);for(int i=0;i<m;i++)if(L[i]==1)nn++;else ff++; double sc=ff>0?nn/ff:1;
    var per=new double[ns];var pm=new double[ns];var s=Score(ty,pg,sh,te,R,w,sc,q==0?per:null,A,B,D,P,L); var z=SH.Select(t=>Score(t,pg,sh,te,R,w,sc,q==0?pm:null,A,B,D,P,L)).ToArray();
    o.WriteLine((q==0?"R ":"S ")+(k-5)+" "+d+" "+best.ToString("F3",ic)+" "+s[0].ToString("F3",ic)+" "+s[1].ToString("F3",ic)+" | "+string.Join(" ",z.Select(v=>v[0].ToString("F3",ic)))+" | "+string.Join(" ",z.Select(v=>v[1].ToString("F3",ic)))+(q==0?" | "+string.Join(" ",per.Select((v,i)=>(v-pm[i]/nS).ToString("F3",ic)))+" | "+string.Join("",R.Select(b=>b?"1":"0")):"")); } } }
}
