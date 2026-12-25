from lib import *
def start(w):
    u=units(w)
    if u[:2]=="qo": return "qo+tall" if u[2:3] in tuple("ktpfTKPF") else "qo+other"
    if u[0] in "CS": return {"C":"ch","S":"sh"}[u[0]]
    if u[0]=="o": return "o+tall" if u[1:2] and u[1] in "ktpfTKPF" else "ol/or/o.."
    if u[0]=="a": return "a"
    if u[0]=="d": return "da" if u[1:2]=="a" else "dCh" if u[1:2] and u[1] in "CS" else "d.."
    if u[0] in "ktpfTKPF": return "tall"
    return u[0]
def end(w):
    u=units(w); return "-dy" if u.endswith("dy") else "-ain" if u.endswith("ain") else "-y" if u[-1]=="y" else "-"+u[-1]
