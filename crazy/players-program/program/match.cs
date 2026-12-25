// unmatched brackets per draw, sheet and pair. args: in out
using System;using System.IO;
class M{static void Main(string[] a){
 var r=new BinaryReader(new BufferedStream(File.OpenRead(a[0]),1<<20));
 int K=r.ReadInt32(),N=r.ReadInt32(),V=r.ReadInt32(),F=r.ReadInt32(),P=r.ReadInt32(),S=r.ReadInt32();
 var X=new int[V][];for(int v=0;v<V;v++){X[v]=new int[F];for(int f=0;f<F;f++)X[v][f]=r.ReadInt16();}
 var nz=new int[V][];for(int v=0;v<V;v++){int c=0;for(int f=0;f<F;f++)if(X[v][f]!=0)c++;nz[v]=new int[c];c=0;for(int f=0;f<F;f++)if(X[v][f]!=0)nz[v][c++]=f;}
 var par=new int[N];for(int i=0;i<N;i++)par[i]=r.ReadInt32(); var sh=new int[N];for(int i=0;i<N;i++)sh[i]=r.ReadInt32();
 var I=new int[P];var J=new int[P];for(int i=0;i<P;i++)I[i]=r.ReadInt32();for(int i=0;i<P;i++)J[i]=r.ReadInt32();
 var ep=new int[F][];var ew=new int[F][];for(int f=0;f<F;f++){ep[f]=new int[N+1];ew[f]=new int[N];} var n=new int[F];
 using(var o=new BinaryWriter(new BufferedStream(File.Create(a[1]),1<<20))){ var w=new int[N];var D=new int[S*P];var buf=new byte[4*S*P];
 for(int k=0;k<K;k++){ Array.Clear(n,0,F);Array.Clear(D,0,D.Length);
  for(int i=0;i<N;i++){w[i]=r.ReadInt32();foreach(int f in nz[w[i]]){ep[f][n[f]]=i;ew[f][n[f]++]=X[w[i]][f];}}
  for(int f=0;f<F;f++)ep[f][n[f]]=int.MaxValue;
  for(int p=0;p<P;p++){int[] A=ep[I[p]],B=ep[J[p]],a1=ew[I[p]],b1=ew[J[p]];int x=0,y=0,cur=-1,bal=0,mn=0,cs=0;
   while(true){int q=Math.Min(A[x],B[y]); int pq=q==int.MaxValue?-2:par[q];
    if(pq!=cur){if(cur>=0)D[cs*P+p]+=bal-2*mn; if(pq==-2)break; cur=pq;cs=sh[q];bal=0;mn=0;}
    if(A[x]==q)bal+=a1[x++]; if(B[y]==q)bal-=b1[y++]; if(bal<mn)mn=bal;}}
  Buffer.BlockCopy(D,0,buf,0,buf.Length);o.Write(buf);}}}}
