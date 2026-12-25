using System; using System.IO; using System.Linq; using System.Text; using System.Collections.Generic; using System.Threading.Tasks;
class Pred {
  const int NC=20, TB=19, TS=1<<TB; float[][] P=new float[NC][]; byte[][] N=new byte[NC][]; int[] slot=new int[NC];
  const int NI=NC+1; float[] W1=new float[8*NI*64], W2=new float[27*NI]; float[] x=new float[NI]; ulong[] h=new ulong[NC];
  static float[] ST=Enumerable.Range(0,4096).Select(i=>(float)Math.Log((i+.5)/(4095.5-i))).ToArray();
  public Pred(){for(int i=0;i<NC;i++){P[i]=new float[TS];N[i]=new byte[TS];}}
  void Reset(){for(int i=0;i<NC;i++){Array.Clear(N[i],0,TS);}for(int i=0;i<W1.Length;i++)W1[i]=.16f;for(int i=0;i<W2.Length;i++)W2[i]=.16f;}
  static ulong H(ulong a,ulong b){a^=b+0x9E3779B97F4A7C15UL+(a<<6)+(a>>2);a*=0xff51afd7ed558ccdUL;a^=a>>33;return a;}
  static ulong HW(List<int> w,int s,int e){ulong r=77;for(int i=Math.Max(0,s);i<e;i++)r=H(r,(ulong)w[i]+1);return r;}
  // text: lines of words of signs. Returns bits spent on lines from index 'from' on
  public double Cost(List<List<int[]>> T,int from){
    Reset(); double bits=0; int t=0; ulong pw=1,pp=2,p3=3,pe2=4,pe1=5,pb2=6,ps=7; int[] c=new int[7]; int nwl=0;
    for(int li=0;li<T.Count;li++){var L=T[li];
      for(int wi=0;wi<L.Count;wi++){var w=L[wi]; ulong cur=11; int place=wi==0?0:(wi==L.Count-1?2:1);
        for(int k=0;k<=w.Length;k++){int s=k<w.Length?w[k]:0;
          ulong o=0;h[0]=1;for(int i=1;i<=6;i++){o=H(o,(ulong)c[i-1]+(ulong)i*64);h[i]=o;}
          h[7]=H(cur,100);h[8]=H(cur,H(pw,101));h[9]=H(cur,H(pp,102));h[10]=H(cur,H(H(pw,pp),103));h[11]=H(cur,H(pe2,104));h[12]=H(cur,H(pe1,105));h[13]=H(cur,H(pb2,106));h[14]=H(cur,H((ulong)place,107));
          h[15]=H((ulong)Math.Min(k,9),H((ulong)c[0],108));h[16]=H(H((ulong)c[1],(ulong)c[2]),109);h[17]=H(cur,H(p3,110));h[18]=H(cur,H(ps,111));h[19]=H((ulong)Math.Min(k,9),H(pw,112));
          int node=1; for(int b=5;b>=0;b--){int bit=(s>>b)&1; int m=0,wm=0;
            for(int i=0;i<NC;i++){ulong z=H(h[i],(ulong)node+1000); int q=(int)(z>>(64-TB)); slot[i]=q; int n=N[i][q]; x[i]=n==0?0:ST[(int)(P[i][q]*4095)]*(n>3?1f:n>1?.8f:.55f); if(n>0){if(i>=1&&i<=6)m=i; if(i==8)wm+=1; if(i==9)wm+=3; if(i==17)wm+=9;}}
            x[NC]=.3f; int a=(m*64+node)*NI,d2=wm*NI; float s1=0,s2=0; for(int i=0;i<NI;i++){s1+=W1[a+i]*x[i];s2+=W2[d2+i]*x[i];}
            float p1=Sq(s1),p2=Sq(s2),p=Sq((s1+s2)*.5f); p=Math.Min(.9998f,Math.Max(.0002f,p)); if(li>=from)bits-=Math.Log(bit==1?p:1-p,2);
            float lr=(float)Math.Max(.0025,.02/Math.Sqrt(1+t/20000.0)); float e1=(bit-p1)*lr,e2=(bit-p2)*lr; for(int i=0;i<NI;i++){W1[a+i]+=e1*x[i];W2[d2+i]+=e2*x[i];}
            for(int i=0;i<NC;i++){int q=slot[i];int n=N[i][q]; float pr=n==0?.5f:P[i][q]; pr+=(bit-pr)/(n+1.6f); P[i][q]=pr; if(n<250)N[i][q]=(byte)(n+1);}
            node=node*2+bit; t++;}
          for(int i=6;i>0;i--)c[i]=c[i-1]; c[0]=s; cur=H(cur,(ulong)s+1);}
        p3=pp;pp=pw; pw=5381;foreach(int s in w)pw=H(pw,(ulong)s+1); ps=H((ulong)Math.Min(w.Length,8),pe1); int l=w.Length; pe1=(ulong)w[l-1]+900; pe2=H((ulong)w[l-1],l>1?(ulong)w[l-2]+1:0); pb2=H((ulong)w[0],l>1?(ulong)w[1]+1:0); nwl++;}
    } return bits; }
  static float Sq(float v){return v>18?1f:v<-18?0f:(float)(1/(1+Math.Exp(-v)));}
}
class R { public char k; public int a,b; public string S(string al){Func<int,string> f=i=>i>0&&i<=al.Length?al[i-1].ToString():"?"; switch(k){case 'M':return f(a)+"="+f(b);case 'X':return "delete "+f(a);case 'R':return "collapse runs";case 'A':return "cut after "+f(a);case 'B':return "cut before "+f(a);case 'a':return "respace: after "+f(a);case 'b':return "respace: before "+f(a);case 'C':return "own chunks "+a;case 'J':return "join words <="+a+(b==0?" to next":" to previous");case 'D':return "join in pairs";case 'E':return "drop last "+a;case 'F':return "drop first "+a;case 'P':return "keep first 2";case 'L':return "keep last 2";}return "?";} }
class Prog {
  static List<List<int[]>> App(List<List<int[]>> T,R r){ if(r.k=='C')return Chunks(T,r.a); var O=new List<List<int[]>>(T.Count);
    foreach(var L in T){var o=new List<int[]>(); int[] carry=null;
      if(r.k=='a'||r.k=='b'){var q=new List<int>();foreach(var w in L)foreach(int s in w){if(r.k=='b'&&s==r.a&&q.Count>0){o.Add(q.ToArray());q.Clear();}q.Add(s);if(r.k=='a'&&s==r.a){o.Add(q.ToArray());q.Clear();}}if(q.Count>0)o.Add(q.ToArray());O.Add(o);continue;}
      if(r.k=='D'){for(int i=0;i<L.Count;i+=2)o.Add(i+1<L.Count?L[i].Concat(L[i+1]).ToArray():L[i]);O.Add(o);continue;}
      if(r.k=='J'){foreach(var w in L){if(r.b==0){var v=carry==null?w:carry.Concat(w).ToArray();if(w.Length<=r.a)carry=v;else{o.Add(v);carry=null;}}else{if(w.Length<=r.a&&o.Count>0)o[o.Count-1]=o[o.Count-1].Concat(w).ToArray();else o.Add(w);}}if(carry!=null)o.Add(carry);O.Add(o);continue;}
      foreach(var w in L){int n=w.Length;switch(r.k){
        case 'M':o.Add(w.Select(s=>s==r.b?r.a:s).ToArray());break;
        case 'X':o.Add(w.Where(s=>s!=r.a).ToArray());break;
        case 'R':o.Add(w.Where((s,i)=>i==0||w[i-1]!=s).ToArray());break;
        case 'A':case 'B':{var q=new List<int>();foreach(int s in w){if(r.k=='B'&&s==r.a&&q.Count>0){o.Add(q.ToArray());q.Clear();}q.Add(s);if(r.k=='A'&&s==r.a){o.Add(q.ToArray());q.Clear();}}if(q.Count>0)o.Add(q.ToArray());break;}
        case 'E':o.Add(n>r.a?w.Take(n-r.a).ToArray():w);break; case 'F':o.Add(n>r.a?w.Skip(r.a).ToArray():w);break;
        case 'P':o.Add(w.Take(2).ToArray());break; case 'L':o.Add(w.Skip(Math.Max(0,n-2)).ToArray());break;}}
      O.Add(o.Where(w=>w.Length>0).ToList());}
    return O; }
  static List<List<int[]>> Chunks(List<List<int[]>> T,int K){ // spaces removed, then the commonest neighbouring pair is joined, K times
    var S=T.Select(L=>L.SelectMany(w=>w).ToList()).ToList(); var ex=new List<int[]>(); for(int i=0;i<64;i++)ex.Add(new[]{i});
    for(int k=0;k<K;k++){var c=new Dictionary<long,int>();foreach(var s in S)for(int i=1;i<s.Count;i++){long z=((long)s[i-1]<<32)|(uint)s[i];int v;c.TryGetValue(z,out v);c[z]=v+1;}
      long best=-1;int bv=2;foreach(var q in c)if(q.Value>bv||(q.Value==bv&&q.Key<best)){bv=q.Value;best=q.Key;} if(best<0)break; int A=(int)(best>>32),B=(int)(best&0xffffffff); ex.Add(ex[A].Concat(ex[B]).ToArray());int id=ex.Count-1;
      foreach(var s in S){int j=0;for(int i=0;i<s.Count;i++){if(i+1<s.Count&&s[i]==A&&s[i+1]==B){s[j++]=id;i++;}else s[j++]=s[i];}s.RemoveRange(j,s.Count-j);}}
    return S.Select(s=>s.Select(i=>ex[i]).ToList()).ToList(); }
  static List<List<int[]>> Shuf(List<List<int[]>> T,int seed){var r=new Random(seed);var O=T.Select(L=>L.ToList()).ToList();int st=0;
    while(st<T.Count){int n=0,e=st;while(e<T.Count&&n<500)n+=T[e++].Count;
      for(int cl=0;cl<3;cl++){var ps=new List<int[]>();for(int i=st;i<e;i++)for(int j=0;j<T[i].Count;j++){int p=j==0?0:(j==T[i].Count-1?2:1);if(p==cl)ps.Add(new[]{i,j});}
        for(int i=ps.Count-1;i>0;i--){int j=r.Next(i+1);var a=ps[i];var b=ps[j];var t=O[a[0]][a[1]];O[a[0]][a[1]]=O[b[0]][b[1]];O[b[0]][b[1]]=t;}}
      st=e;}return O;}
  [ThreadStatic] static Pred pr; static double C(List<List<int[]>> T,int from){if(pr==null)pr=new Pred();return pr.Cost(T,from);}
  static List<List<int[]>> All(List<List<int[]>> T,List<R> q){foreach(var r in q)T=App(T,r);return T;}
  static int NW(List<List<int[]>> T,int from){int n=0;for(int i=from;i<T.Count;i++)n+=T[i].Count;return n;}
  // order bits a word: versions[0] is the true text, the others are shuffled
  static double D(List<List<int[]>>[] V,int from,List<R> q,int words){double[] b=new double[V.Length];Parallel.For(0,V.Length,PO,i=>b[i]=C(All(V[i],q),from));return (b.Skip(1).Average()-b[0])/words;}
  static ParallelOptions PO=new ParallelOptions();
  static void Main(string[] a){ PO.MaxDegreeOfParallelism=int.Parse(a[0]); int rounds=int.Parse(a[1]);
    foreach(string f in a.Skip(2)){ var t0=DateTime.Now; var raw=File.ReadAllLines(f,Encoding.UTF8).Select(l=>l.Split(new[]{' '},StringSplitOptions.RemoveEmptyEntries)).Where(l=>l.Length>0).ToList();
      string al=new string(raw.SelectMany(l=>l).SelectMany(w=>w).GroupBy(c=>c).OrderByDescending(g=>g.Count()).ThenBy(g=>g.Key).Select(g=>g.Key).ToArray()); if(al.Length>62)al=al.Substring(0,62);
      var T=raw.Select(l=>l.Select(w=>w.Select(c=>al.IndexOf(c)+1).Where(s=>s>0).ToArray()).Where(w=>w.Length>0).ToList()).ToList();
      var H=new[]{new List<List<int[]>>(),new List<List<int[]>>()}; int n=0; foreach(var L in T){H[(n/500)%2].Add(L);n+=L.Count;}
      int K=Math.Min(12,al.Length); var rs=new List<R>(); for(int i=1;i<=K;i++)for(int j=i+1;j<=K;j++)rs.Add(new R{k='M',a=i,b=j}); foreach(char k in "XABab")for(int i=1;i<=K;i++)rs.Add(new R{k=k,a=i}); foreach(int k in new[]{50,150,500,1500})rs.Add(new R{k='C',a=k});
      rs.Add(new R{k='R'});rs.Add(new R{k='D'});rs.Add(new R{k='P'});rs.Add(new R{k='L'}); for(int i=1;i<=2;i++){rs.Add(new R{k='E',a=i});rs.Add(new R{k='F',a=i});rs.Add(new R{k='J',a=i,b=0});rs.Add(new R{k='J',a=i,b=1});}
      double all0=D(new[]{T}.Concat(Enumerable.Range(1,4).Select(s=>Shuf(T,s))).ToArray(),0,new List<R>(),n); double bpw=C(T,0)/n;
      double bef=0,aft=0; var names=new List<string>(); 
      for(int d=0;d<2;d++){ var A=H[d];var B=H[1-d]; int na=NW(A,0),nb=NW(B,0); var VA=new[]{A,Shuf(A,11),Shuf(A,12)}; var q=new List<R>(); double cur=D(VA,0,q,na); var log=new StringBuilder(string.Format("{0:0.000}",cur));
        var all=rs; for(int z=0;z<rounds;z++){ var bs=new double[rs.Count*3]; Parallel.For(0,rs.Count*3,PO,i=>{var qq=new List<R>(q);qq.Add(rs[i/3]);bs[i]=C(All(VA[i%3],qq),0);});
          int best=-1;double bv=cur+.01;for(int i=0;i<rs.Count;i++){double v=((bs[3*i+1]+bs[3*i+2])/2-bs[3*i])/na;if(v>bv){bv=v;best=i;}} if(best<0)break; q.Add(rs[best]);cur=bv; string nm=rs[best].S(al); if(z==0){rs=Enumerable.Range(0,rs.Count).OrderByDescending(i=>(bs[3*i+1]+bs[3*i+2])/2-bs[3*i]).Select((i,rk)=>new{i,rk}).Where(v=>v.rk<40||rs[v.i].k=='J'||rs[v.i].k=='D').Select(v=>rs[v.i]).ToList();}log.Append(string.Format(" > {0} {1:0.000}",nm,bv)); } rs=all;
        var AB=A.Concat(B).ToList(); var VB=new[]{AB}.Concat(Enumerable.Range(21,4).Select(s=>Shuf(A,s).Concat(Shuf(B,s+50)).ToList())).ToArray(); double x0=D(VB,A.Count,new List<R>(),nb),x1=D(VB,A.Count,q,nb); bef+=x0/2;aft+=x1/2; names.Add(string.Format("     half {0}: chosen on seen pages {1} | unseen {2:0.000} > {3:0.000}",d+1,log,x0,x1)); }
      Console.WriteLine("{0,-34} {1,6} words {2,6:0.00} bits a word | order, whole text {3,6:0.000} | unseen pages: before {4,6:0.000} after {5,6:0.000} gain {6,6:+0.000;-0.000} | {7:0}s",Path.GetFileNameWithoutExtension(f),n,bpw,all0,bef,aft,aft-bef,(DateTime.Now-t0).TotalSeconds); foreach(var s in names)Console.WriteLine(s); Console.Out.Flush(); } } }
