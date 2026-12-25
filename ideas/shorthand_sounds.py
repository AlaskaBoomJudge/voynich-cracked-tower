"""If the signs are medieval shorthand marks used for their sound, they should be tied to a place in the word as shorthand marks are.
Compares place-tying and next-sign surprise for plain Latin, crude shorthand Latin and the Voynich, then lists where each common sign sits."""
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from sounds import *
    import shorthand as SH
def heavy(w):
    """crude, heavier shorthand: also signs for common syllables anywhere"""
    w = SH.scribe(w)
    for a, b in (("er", "7"), ("ra", "a'"), ("ri", "i'"), ("en", "~"), ("an", "~"), ("in", "~"), ("ti", "t'"), ("tr", "t"), ("st", "f")): w = w.replace(a, b[0])
    return w
Vj = [units(w) for w in V_()]; LAT = G.words(P, True)
print(f"{'':34s}{'signs':>6s}{'locked to place':>17s}{'next-sign surprise':>20s}")
for t, W in [("Latin, plain", LAT), ("Latin, shorthand", [SH.scribe(w) for w in LAT]), ("Latin, heavier shorthand", [heavy(w) for w in LAT]), ("Voynich, joined signs", Vj)]:
    print(f"{t:34s}{len(set(''.join(W))):6d}{locked(W):13.2f} bits{h2(W):15.2f} bits")
def where(W, n, only=None):
    J = collections.defaultdict(collections.Counter)
    for w in W:
        if len(w) > 2:
            for i, c in enumerate(w): J[c]["first" if i == 0 else "last" if i == len(w) - 1 else "middle"] += 1
    for c in only or sorted(J, key=lambda c: -sum(J[c].values()))[:n]:
        s = sum(J[c].values()); print(f"   {c}  {s:6d}   first {J[c]['first']/s:5.0%}  middle {J[c]['middle']/s:5.0%}  last {J[c]['last']/s:5.0%}")
print("\nVoynich signs"); where(Vj, 20)
print("\nThe '9' in the crude shorthand Latin (con-, -us, -bus) and other marks"); where([SH.scribe(w) for w in LAT], 0, ["9", "4", "~", "8", "7", "2"])
