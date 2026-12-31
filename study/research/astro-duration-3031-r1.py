"""Finite sample interval controls; no ephemeris dependency."""

def intervals(ts,vals,threshold):
    """Piecewise-linear crossing interpolation, inclusive scalar <= threshold."""
    if len(ts)!=len(vals) or len(ts)<2 or any(b<=a for a,b in zip(ts,ts[1:])):
        raise ValueError('aligned increasing time samples required')
    out=[]
    start=ts[0] if vals[0]<=threshold else None
    for a,b,x,y in zip(ts,ts[1:],vals,vals[1:]):
        if (x<=threshold)==(y<=threshold):
            continue
        q=a+(b-a)*(threshold-x)/(y-x)
        if y<=threshold:
            start=q
        else:
            out.append((start,q))
            start=None
    if start is not None:
        out.append((start,ts[-1]))
    return out


def measures(spans,retro):
    """Total, longest continuous interval, intersection with ONE retro interval."""
    lengths=[b-a for a,b in spans]
    return (sum(lengths), max(lengths,default=0),
            sum(max(0,min(b,retro[1])-max(a,retro[0])) for a,b in spans))
