from stats import *; from hcap import *
for nm,f in(("Chirino",CH),("Egerton",EG),("Spanish",SP),("English",EN)):
    s=f(); stat(nm,s)
    for k in(2,3,5): stat(f"{nm} {k} spellings",spell(s,k))
    stat(f"{nm} 70/15/15 spell",spellm(s))
    for p in(.1,.2,.3): stat(f"{nm} split/join {p}",cut(sj(s,p),N))
    for q in(.5,.8): stat(f"{nm} blur {q}",blur(s,q))
    stat(f"{nm} 10481",f(10481)); stat(f"{nm} 5000",f(5000))
    stat(f"{nm} combo mild",sj(spellm(s),.1)); 
    stat(f"{nm} combo 10481",sj(spellm(f(10481)),.1))
stat("Chirino+Spanish mix",mixbook(CH(),SP(),N)); stat("Chirino+Crescenzi mix",mixbook(CH(),book(HID["italianmed"][0]),N)); stat("Egerton+Bacon mix",mixbook(EG(),book(HID["latin"][4]),N)); stat("Chirino+Lapidario mix",mixbook(CH(),book(HID["castilian"][1]),N))
for h in "23": stat("Voynich ZL "+h,vtext("ZL",h)); stat("Voynich IT "+h,vtext("IT",h))
