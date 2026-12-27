"""Trial versions of reel-36 (Day 81). Parts are frames (30 fps) of the ORIGINAL edit, in play order. drop = part index where music drop 1 lands, drop2 = where drop 2 lands."""
V={
'81-4':dict(head=['I ate soy chunks through','my whole transformation'],parts=[(611,719),(0,244),(371,459),(719,827)],drop=2,drop2=3,gym=[440,458,477,496,515,528,548]),
}
def starts(v):
    o=[0]
    for a,b in V[v]['parts']: o.append(o[-1]+b-a)
    return o
def fmap(v): return [f for a,b in V[v]['parts'] for f in range(a,b)]
