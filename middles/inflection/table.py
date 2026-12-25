import json,sys
f=sys.argv[1]; R=[json.loads(l) for l in open(f,encoding="utf8")]; R.sort(key=lambda o:(o["rule"],o["case"][1]=="all",o["case"][0],o["case"][2],o["case"][1],str(o["case"][3])))
print(f"{'case':52s} rule     n    move | d1 all/same/unlike, unlike mb | d2 | d3 | far | B2 z,score  B1 | C page mid,end z (mb) share | S mid,end z")
for o in R:
    c=o["case"]
    if "error" in o: print(c,o["rule"],o["error"]); continue
    A=o["A"]; s=f"{c[0]+' '+str(c[2])[:34]+' '+c[1]+' '+str(c[3]):52s} {o['rule']:7s} {o['n']:5d} {A['move']:.2f} |"
    for d in("1","2","3","far"): a=A[d]; s+=f" {a['all']:5.1f} {a['same']:5.1f} {a['unlike']:5.1f} {1000*a['ubits']:4.0f} |"
    s+=f" {o['B2']['z']:5.1f} {o['B2']['score']:5.2f} {o['B1']['z']:5.1f} {o['B1']['score']:5.2f} | {o['C']['middle'][1]:5.1f} {o['C']['ending'][1]:5.1f} ({1000*o['C']['middle'][0]:.0f},{1000*o['C']['ending'][0]:.0f}) {o['C']['stem share']:.2f}"
    if o["S"]: s+=f" | {o['S']['middle'][1]:5.1f} {o['S']['ending'][1]:5.1f}"
    print(s)
