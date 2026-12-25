// Same score and same search as guides/match2.py (small starts, best grown step by step, swaps with annealing), only faster.
// Usage: st_solve.exe jobs.bin out.bin threads
using System; using System.IO; using System.Collections.Generic; using System.Threading; using System.Threading.Tasks;
class Job{ public int K,M,seed,isl,n0,steps; public int[] st; public double[] f; public double[] N; public double[][] C,W; public double[] L; public double[] val; public int[][] sol; }
class Island{
  Job J; Random r; int KK,MM; 
  int[][] nzI=new int[3][],nzJ=new int[3][]; double[][] nzV=new double[3][]; 
  public Island(Job j,int seed){J=j;r=new Random(seed);KK=j.K;MM=j.M;}
  double Gauss(){double u=1-r.NextDouble(),v=r.NextDouble();return Math.Sqrt(-2*Math.Log(u))*Math.Cos(2*Math.PI*v);}
  // problem of size K x M; W[k] = log ratio, W[k+3] = ratio-1
  int K,M; double[] L,ES; double[][] C,W,V; int[][][] nO=new int[3][][],nI=new int[3][][];
  void Set(int k,int m){lc=null;K=k;M=m;L=new double[k*m];for(int i=0;i<k;i++)for(int j=0;j<m;j++)L[i*m+j]=J.L[i*MM+j];
    C=new double[3][];W=new double[6][];
    for(int d=0;d<3;d++){C[d]=new double[k*k];for(int i=0;i<k;i++)for(int j=0;j<k;j++)C[d][i*k+j]=J.C[d][i*KK+j];
      var a=new List<int>();var b=new List<int>();var v=new List<double>();for(int i=0;i<k;i++)for(int j=0;j<k;j++)if(C[d][i*k+j]!=0){a.Add(i);b.Add(j);v.Add(C[d][i*k+j]);}nzI[d]=a.ToArray();nzJ[d]=b.ToArray();nzV[d]=v.ToArray();}
    V=new double[3][];ES=new double[m*m];for(int d=0;d<6;d++){W[d]=new double[m*m];for(int i=0;i<m;i++)for(int j=0;j<m;j++)W[d][i*m+j]=J.W[d][i*MM+j];}
    for(int d=0;d<3;d++){V[d]=new double[m*m];for(int i=0;i<m;i++)for(int j=0;j<m;j++){V[d][i*m+j]=W[d][j*m+i];ES[i*m+j]-=J.N[d]*(W[d+3][i*m+j]+W[d+3][j*m+i]);}
      nO[d]=new int[k][];nI[d]=new int[k][];for(int i=0;i<k;i++){var a=new List<int>();var b=new List<int>();for(int j=0;j<k;j++){if(j==i)continue;if(C[d][i*k+j]!=0)a.Add(j);if(C[d][j*k+i]!=0)b.Add(j);}nO[d][i]=a.ToArray();nI[d][i]=b.ToArray();}}
  }
  // H = sum A P B' + A' P B, for soft P
  double[] Lin(double[] P){var H=new double[K*M];
    for(int d=0;d<3;d++){double[] w=W[d],wt=V[d];
      var X=new double[K*M];var Y=new double[K*M]; // X=P B' (X[k,m]=sum_l P[k,l] B[m,l]); Y=P B
      for(int k=0;k<K;k++){for(int l=0;l<M;l++){double p=P[k*M+l];if(p==0)continue;int o=l*M;for(int m=0;m<M;m++){X[k*M+m]+=p*wt[o+m];Y[k*M+m]+=p*w[o+m];}}}
      for(int q=0;q<nzV[d].Length;q++){int i=nzI[d][q],j=nzJ[d][q];double v=nzV[d][q];int a=i*M,b=j*M;for(int m=0;m<M;m++){H[a+m]+=v*X[b+m];H[b+m]+=v*Y[a+m];}}
    }
    var s=new double[M];for(int k=0;k<K;k++)for(int l=0;l<M;l++)s[l]+=J.f[k]*P[k*M+l];var x=new double[M];for(int l=0;l<M;l++){double q=s[l];if(q==0)continue;int o=l*M;for(int m=0;m<M;m++)x[m]+=q*ES[o+m];}
    for(int k=0;k<K;k++){double g=J.f[k];int o=k*M;for(int m=0;m<M;m++)H[o+m]+=g*x[m];}
    return H;}
  int[] lc; double[] lh;
  double[] LinHard(int[] c){int ch=0;if(lc!=null)for(int k=0;k<K;k++)if(lc[k]!=c[k])ch++;double[] H;
    if(lc==null||ch*3>K)H=LinHard0(c);
    else{H=(double[])lh.Clone();if(ch>0){var x=new double[M];
      for(int k=0;k<K;k++){if(lc[k]==c[k])continue;int a=c[k]*M,b=lc[k]*M;double f=J.f[k];for(int m=0;m<M;m++)x[m]+=f*(ES[a+m]-ES[b+m]);
        for(int d=0;d<3;d++){double[] w=W[d],wt=V[d],A=C[d];foreach(int i in nI[d][k]){double v=A[i*K+k];int o=i*M;for(int m=0;m<M;m++)H[o+m]+=v*(wt[a+m]-wt[b+m]);}foreach(int i in nO[d][k]){double v=A[k*K+i];int o=i*M;for(int m=0;m<M;m++)H[o+m]+=v*(w[a+m]-w[b+m]);}
          double q=A[k*K+k];if(q!=0){int o=k*M;for(int m=0;m<M;m++)H[o+m]+=q*(wt[a+m]-wt[b+m]+w[a+m]-w[b+m]);}}}
      for(int k=0;k<K;k++){double g=J.f[k];int o=k*M;for(int m=0;m<M;m++)H[o+m]+=g*x[m];}}}
    lc=(int[])c.Clone();lh=H;return H;}
  double[] LinHard0(int[] c){var H=new double[K*M];
    for(int d=0;d<3;d++){double[] w=W[d],wt=V[d];
      for(int q=0;q<nzV[d].Length;q++){int i=nzI[d][q],j=nzJ[d][q];double v=nzV[d][q];int a=i*M,b=j*M,ci=c[i]*M,cj=c[j]*M;for(int m=0;m<M;m++){H[a+m]+=v*wt[cj+m];H[b+m]+=v*w[ci+m];}}}
    var x=new double[M];for(int k=0;k<K;k++){double f=J.f[k];int l=c[k]*M;for(int m=0;m<M;m++)x[m]+=f*ES[l+m];}
    for(int k=0;k<K;k++){double g=J.f[k];int o=k*M;for(int m=0;m<M;m++)H[o+m]+=g*x[m];}
    return H;}
  double Val(double[] H,int[] c){double v=0;for(int i=0;i<K;i++)v+=.5*H[i*M+c[i]]+L[i*M+c[i]];return v;}
  // best one-to-one choice, rows K <= columns M, maximise
  static int[] LSA(double[] S,int n,int m){var u=new double[n+1];var v=new double[m+1];var p=new int[m+1];var way=new int[m+1];var minv=new double[m+1];var used=new bool[m+1];
    var has=new bool[n+1];for(int i=1;i<=n;i++){int o=(i-1)*m-1,bj=1;double b=1e300;for(int j=1;j<=m;j++){double x=-S[o+j];if(x<b){b=x;bj=j;}}u[i]=b;if(p[bj]==0){p[bj]=i;has[i]=true;}}
    for(int i=1;i<=n;i++){if(has[i])continue;p[0]=i;int j0=0;for(int j=0;j<=m;j++){minv[j]=1e300;used[j]=false;}
      do{used[j0]=true;int i0=p[j0],j1=0;double delta=1e300;int o=(i0-1)*m-1;double ui=u[i0];
        for(int j=1;j<=m;j++)if(!used[j]){double cur=-S[o+j]-ui-v[j];if(cur<minv[j]){minv[j]=cur;way[j]=j0;}if(minv[j]<delta){delta=minv[j];j1=j;}}
        for(int j=0;j<=m;j++)if(used[j]){u[p[j]]+=delta;v[j]-=delta;}else minv[j]-=delta;
        j0=j1;}while(p[j0]!=0);
      do{int j1=way[j0];p[j0]=p[j1];j0=j1;}while(j0!=0);}
    var c=new int[n];for(int j=1;j<=m;j++)if(p[j]>0)c[p[j]-1]=j-1;return c;}
  int[] Solve(double[] P,int it,out double val){var H=Lin(P);var g=new double[K*M];
    for(int t=0;t<it;t++){for(int i=0;i<g.Length;i++)g[i]=H[i]+L[i];var c=LSA(g,K,M);var R=LinHard(c);double l=0,q=0;
      // d = R-P ; l=<g,d>; q=<d,h(d)>/2
      for(int i=0;i<K;i++)for(int m=0;m<M;m++){int z=i*M+m;double d=(c[i]==m?1:0)-P[z];l+=g[z]*d;q+=.5*d*(R[z]-H[z]);}
      double s=q>=0?1:Math.Min(1,-l/(2*q));if(l<1e-6)break;
      for(int z=0;z<P.Length;z++){P[z]*=1-s;H[z]+=s*(R[z]-H[z]);}for(int i=0;i<K;i++)P[i*M+c[i]]+=s;}
    for(int i=0;i<g.Length;i++)g[i]=H[i]+L[i];var b=LSA(g,K,M);var Hb=LinHard(b);double vb=Val(Hb,b);
    for(int t=0;t<30;t++){for(int i=0;i<g.Length;i++)g[i]=Hb[i]+L[i];var c=LSA(g,K,M);var Hc=LinHard(c);double vc=Val(Hc,c);if(vc<=vb+1e-9)break;b=c;Hb=Hc;vb=vc;}
    val=vb;return b;}
  double[] Start(double noise){var X=new double[K*M];for(int i=0;i<K;i++){double mx=-1e300;for(int m=0;m<M;m++){double x=L[i*M+m]-noise*Math.Log(-Math.Log(1-r.NextDouble()));X[i*M+m]=x;if(x>mx)mx=x;}for(int m=0;m<M;m++)X[i*M+m]=Math.Exp((X[i*M+m]-mx)/2);}
    for(int t=0;t<=50;t++){for(int i=0;i<K;i++){double s=0;for(int m=0;m<M;m++)s+=X[i*M+m];for(int m=0;m<M;m++)X[i*M+m]/=s;}if(t==50)break;
      for(int m=0;m<M;m++){double s=0;for(int i=0;i<K;i++)s+=X[i*M+m];double q=Math.Min(1,1/Math.Max(s,1e-12));for(int i=0;i<K;i++)X[i*M+m]*=q;}}
    return X;}
  double DMove(int i,int j,int[] c){int o=c[i];int jo=j*M,oo=o*M;double D=L[i*M+j]-L[i*M+o];
    for(int d=0;d<3;d++){double[] A=C[d],w=W[d],wt=V[d];double s=0;
      foreach(int k in nO[d][i]){int ck=c[k];s+=A[i*K+k]*(w[jo+ck]-w[oo+ck]);}foreach(int k in nI[d][i]){int ck=c[k];s+=A[k*K+i]*(wt[jo+ck]-wt[oo+ck]);}
      D+=s+A[i*K+i]*(w[jo+j]-w[oo+o]);}
    double q=0;for(int k=0;k<K;k++){int ck=c[k];q+=J.f[k]*(ES[jo+ck]-ES[oo+ck]);}q-=J.f[i]*(ES[jo+o]-ES[oo+o]);
    return D+J.f[i]*(q+.5*J.f[i]*(ES[jo+j]-ES[oo+o]));}
  int[] Anneal(int[] c0,int steps,double t0,double t1,out double best){var c=(int[])c0.Clone();var own=new int[M];for(int m=0;m<M;m++)own[m]=-1;for(int i=0;i<K;i++)own[c[i]]=i;
    double cur=Val(LinHard(c),c);best=cur;var bc=(int[])c.Clone();var cum=new double[K];double s0=0;for(int i=0;i<K;i++){s0+=Math.Pow(i+1,-.5);cum[i]=s0;}
    for(int s=0;s<steps;s++){double x=r.NextDouble()*s0;int i=Array.BinarySearch(cum,x);if(i<0)i=~i;if(i>=K)i=K-1;int j=(int)((double)i*M/K+Gauss()*M*.35);if(j<0)j=0;if(j>=M)j=M-1;double U=r.NextDouble();int o=c[i];if(o==j)continue;
      int k=own[j];double T=t0*Math.Pow(t1/t0,(double)s/steps);double d=DMove(i,j,c);if(k>=0){c[i]=j;d+=DMove(k,o,c);c[i]=o;}
      if(d>0||U<Math.Exp(d/T)){c[i]=j;own[j]=i;own[o]=k;if(k>=0)c[k]=o;cur+=d;if(cur>best+1e-9){best=cur;Array.Copy(c,bc,K);}}}
    return bc;}
  int[] Grow(int[] c,int k2,int m2,out double val){Set(k2,m2);int k=c.Length;var P=new double[K*M];for(int i=0;i<k;i++)P[i*M+c[i]]=1;
    if(K>k){var g=Lin(P);var us=new bool[M];foreach(int x in c)us[x]=true;var fr=new List<int>();for(int m=0;m<M;m++)if(!us[m])fr.Add(m);var S=new double[(K-k)*fr.Count];for(int i=k;i<K;i++)for(int m=0;m<fr.Count;m++)S[(i-k)*fr.Count+m]=g[i*M+fr[m]]+L[i*M+fr[m]];var cc=LSA(S,K-k,fr.Count);for(int i=k;i<K;i++)P[i*M+fr[cc[i-k]]]=1;}
    return Solve(P,30,out val);}
  public void Run(out double val,out int[] sol){Set(J.st[0],J.st[1]);var pool=new List<KeyValuePair<double,int[]>>();var seen=new HashSet<string>();double[] ns={1,2,4};
    for(int s=0;s<J.n0;s++){double v;var c=Solve(Start(ns[r.Next(3)]),30,out v);if(seen.Add(string.Join(",",c)))pool.Add(new KeyValuePair<double,int[]>(v,c));}
    pool.Sort((a,b)=>b.Key.CompareTo(a.Key));var p2=new List<KeyValuePair<double,int[]>>();for(int i=0;i<Math.Min(6,pool.Count);i++){double v;var c=Anneal(pool[i].Value,J.steps,6,.3,out v);p2.Add(new KeyValuePair<double,int[]>(v,c));}
    p2.Sort((a,b)=>b.Key.CompareTo(a.Key));if(p2.Count>3)p2.RemoveRange(3,p2.Count-3);
    for(int z=2;z<J.st.Length;z+=2){var nw=new List<KeyValuePair<double,int[]>>();foreach(var x in p2){double v;var c=Grow(x.Value,J.st[z],J.st[z+1],out v);c=Anneal(c,J.steps,3,.3,out v);nw.Add(new KeyValuePair<double,int[]>(v,c));}nw.Sort((a,b)=>b.Key.CompareTo(a.Key));p2=nw;}
    val=p2[0].Key;sol=p2[0].Value;}
}
class Prog{
  static double[] RD(BinaryReader b,int n){var by=b.ReadBytes(n*4);var f=new float[n];Buffer.BlockCopy(by,0,f,0,n*4);var o=new double[n];for(int i=0;i<n;i++)o[i]=f[i];return o;}
  static void Main(string[] a){var gs=new List<double[][]>();var jobs=new List<Job>();
    using(var b=new BinaryReader(new BufferedStream(File.OpenRead(a[0]),1<<20))){int ng=b.ReadInt32();var gm=new List<int>();for(int g=0;g<ng;g++){int m=b.ReadInt32();var W=new double[6][];for(int d=0;d<6;d++)W[d]=RD(b,m*m);gs.Add(W);gm.Add(m);}
      int nj=b.ReadInt32();for(int q=0;q<nj;q++){var j=new Job();int g=b.ReadInt32();j.W=gs[g];j.M=gm[g];j.K=b.ReadInt32();j.seed=b.ReadInt32();j.isl=b.ReadInt32();j.n0=b.ReadInt32();j.steps=b.ReadInt32();int ns=b.ReadInt32();j.st=new int[ns];for(int i=0;i<ns;i++)j.st[i]=b.ReadInt32();j.N=RD(b,3);j.f=RD(b,j.K);j.C=new double[3][];for(int d=0;d<3;d++)j.C[d]=RD(b,j.K*j.K);j.L=RD(b,j.K*j.M);j.val=new double[j.isl];j.sol=new int[j.isl][];jobs.Add(j);}}
    var todo=new List<int[]>();for(int q=0;q<jobs.Count;q++)for(int i=0;i<jobs[q].isl;i++)todo.Add(new int[]{q,i});
    int next=-1;var th=new Thread[int.Parse(a[2])];for(int t=0;t<th.Length;t++){th[t]=new Thread(()=>{while(true){int n=Interlocked.Increment(ref next);if(n>=todo.Count)return;var J=jobs[todo[n][0]];int i=todo[n][1];double v;int[] s;new Island(J,J.seed*1000+i).Run(out v,out s);J.val[i]=v;J.sol[i]=s;}},1<<24);th[t].Start();}foreach(var t in th)t.Join();
    using(var w=new BinaryWriter(File.Create(a[1])))foreach(var j in jobs)for(int i=0;i<j.isl;i++){w.Write(j.val[i]);foreach(int x in j.sol[i])w.Write(x);}
  }}
