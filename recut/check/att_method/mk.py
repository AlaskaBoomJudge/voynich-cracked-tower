import sys
s=open(sys.argv[1],encoding="utf8").read()
s=s.replace("const int NC=20, TB=19, TS=1<<TB;","const int NC=20; static int TB=19, TS=1<<19; public static void SetTB(int b){TB=b;TS=1<<b;}")
i=s.index("  static void Main"); s=s[:i]+'''  static void Main(string[] a){ PO.MaxDegreeOfParallelism=int.Parse(a[0]); Pred.SetTB(int.Parse(a[1]));
    Parallel.ForEach(File.ReadAllLines(a[2]),PO,f=>{ int from=0; var T=new List<List<int[]>>(); foreach(var l in File.ReadAllLines(f,Encoding.UTF8)){ if(l=="@"){from=T.Count;continue;} var o=l.Split(new[]{' '},StringSplitOptions.RemoveEmptyEntries).Select(w=>w.Select(c=>(int)c-0x4E00).ToArray()).ToList(); if(o.Count>0)T.Add(o); }
      double c=C(T,from); lock(PO)Console.WriteLine("{0}\\t{1}\\t{2:0.00}",Path.GetFileNameWithoutExtension(f),NW(T,from),c); }); } }'''
open("cost2.cs","w",encoding="utf8").write(s)
