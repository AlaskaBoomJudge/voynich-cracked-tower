from stats import *; from hcap import *
for nm,f in(("Chirino",CH),("Spanish",SP)):
    for q in(.3,.45,.6): stat(f"{nm} 2 spell+blur {q}",spell(blur(f(),q),2))
for q in(.6,.7,.8,.9): stat(f"Egerton blur {q}",blur(EG(),q))
