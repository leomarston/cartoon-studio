"""Flat colour plus a cut, swelling ink line. Angular hand for the action show.

A Pen holds a canvas, a stack of matrices and a stack of warps. Shapes are SVG
path strings (M L Q C Z, absolute) in model space, flattened to dense points, so
a warp can bend a whole body. The line is measured in screen pixels.
"""
import math, re, functools, numpy as np, skia

def col(h, a=1.0):
    h = h.lstrip('#'); return skia.Color(int(h[0:2],16), int(h[2:4],16), int(h[4:6],16), int(255*a))

_tok = re.compile(r'[MLQCZ]|-?\d*\.?\d+(?:e-?\d+)?')

@functools.lru_cache(maxsize=20000)
def flat(s, step=7.0):
    """SVG string -> tuple of (Nx2 array, closed)"""
    t = _tok.findall(s); i = 0; out = []; cur = None; cmd = None
    def num(k):
        nonlocal i
        v = [float(x) for x in t[i:i+k]]; i += k; return v
    def seg(f, L):
        n = max(1, int(L/step)); u = np.linspace(0, 1, n+1)[1:, None]
        cur.extend(f(u))
    while i < len(t):
        if t[i] in 'MLQCZ': cmd = t[i]; i += 1
        if cmd == 'M':
            if cur: out.append((np.array(cur), False))
            cur = [np.array(num(2))]; cmd = 'L'
        elif cmd == 'Z':
            if cur is not None:
                a, b = cur[-1], cur[0]
                if np.hypot(*(a-b)) > .01: seg(lambda u: a+(b-a)*u, np.hypot(*(b-a)))
                out.append((np.array(cur), True)); cur = None
        elif cmd == 'L':
            a = cur[-1]; b = np.array(num(2)); seg(lambda u: a+(b-a)*u, np.hypot(*(b-a)))
        elif cmd == 'Q':
            a = cur[-1]; v = num(4); b, c = np.array(v[:2]), np.array(v[2:])
            seg(lambda u: (1-u)**2*a+2*u*(1-u)*b+u*u*c, 1.6*(np.hypot(*(b-a))+np.hypot(*(c-b))))
        elif cmd == 'C':
            a = cur[-1]; v = num(6); b, c, d = map(np.array, (v[:2], v[2:4], v[4:]))
            seg(lambda u: (1-u)**3*a+3*u*(1-u)**2*b+3*u*u*(1-u)*c+u**3*d, 1.6*(np.hypot(*(b-a))+np.hypot(*(c-b))+np.hypot(*(d-c))))
    if cur is not None and len(cur) > 1: out.append((np.array(cur), False))
    return tuple(out)

def topath(cs):
    p = skia.Path()
    for q, closed in cs: p.addPoly([skia.Point(float(x), float(y)) for x, y in q], closed)
    if len(cs) > 1: p.setFillType(skia.PathFillType.kEvenOdd)      # a second contour is a hole
    return p

class Pen:
    def __init__(s, w, h, bg='#ffffff'):
        s.surf = skia.Surface(w, h); s.c = s.surf.getCanvas(); s.w, s.h = w, h
        s.c.clear(col(bg) if bg else 0); s.m = [np.eye(3)]; s.warps = [[]]
        s.ink_col = '#10151c'; s.lw = 4.0; s.sil = None

    # --- space
    def push(s, x=0, y=0, sx=1, sy=None, rot=0, skew=0, warp=None):
        sy = sx if sy is None else sy; r = math.radians(rot); c, d = math.cos(r), math.sin(r)
        m = np.array([[1,0,x],[0,1,y],[0,0,1.]]) @ np.array([[c,-d,0],[d,c,0],[0,0,1]]) @ np.array([[1,skew,0],[0,1,0],[0,0,1.]]) @ np.diag([sx,sy,1.])
        # a warp belongs to the space it was pushed in: keep (warp, matrix inside it)
        s.m.append(s.m[-1] @ m); s.warps.append(s.warps[-1] + ([(warp, s.m[-1])] if warp else []))
        return s
    def pop(s): s.m.pop(); s.warps.pop()
    def __enter__(s): return s
    def __exit__(s, *a): s.pop()

    def pts(s, q):
        M = s.m[-1]; ws = s.warps[-1]
        for f, W in reversed(ws):
            A = np.linalg.inv(W) @ M if M is not W else np.eye(3)
            q = np.asarray(f(q @ A[:2,:2].T + A[:2,2])); M = W
        return q @ M[:2,:2].T + M[:2,2]
    def cs(s, p):
        src = flat(p) if isinstance(p, str) else p
        return [(s.pts(q), c) for q, c in src]
    def T(s, p): return topath(s.cs(p))

    # --- marks
    def _draw(s, q, paint, clip):
        if clip is not None:
            s.c.save(); s.c.clipPath(s.T(clip), skia.ClipOp.kIntersect, True); s.c.drawPath(q, paint); s.c.restore()
        else: s.c.drawPath(q, paint)
    def fill(s, p, c, a=1.0, clip=None):
        if s.sil: c, a = s.sil, 1.0
        s._draw(s.T(p), skia.Paint(AntiAlias=True, Color=col(c, a)), clip)

    def line(s, p, w=None, c=None, taper=.35, corner=32, side=.30, a=1.0, clip=None):
        """swelling line, cut at every corner. taper: width left at the ends."""
        if s.sil: return
        w = (w or 1.0) * s.lw; out = skia.Path(); caps = skia.Path()
        for q, closed in s.cs(p):
            d = np.hypot(*np.diff(q, axis=0).T); keep = np.r_[True, d > .05]; q = q[keep]
            if len(q) < 2: continue
            v = np.diff(q, axis=0); an = np.arctan2(v[:,1], v[:,0])
            turn = np.abs((np.diff(an)+math.pi) % (2*math.pi) - math.pi) > math.radians(corner)
            cuts = [0] + [i+1 for i in np.nonzero(turn)[0]] + [len(q)-1]
            for a0, b0 in zip(cuts[:-1], cuts[1:]):
                pp = q[a0:b0+1]
                if len(pp) < 2: continue
                L = np.r_[0, np.cumsum(np.hypot(*np.diff(pp, axis=0).T))]; ln = L[-1]
                if ln < .5: continue
                n = max(4, int(ln/3)); t = np.linspace(0, ln, n+1)
                pp = np.stack([np.interp(t, L, pp[:,0]), np.interp(t, L, pp[:,1])], 1)
                tt = np.gradient(pp, axis=0); tt /= np.maximum(np.hypot(*tt.T)[:,None], 1e-6)
                u = t/ln; prof = taper+(1-taper)*np.sin(np.pi*u)**.55
                if ln < 26: prof = np.maximum(prof*.8, .45)
                h = w*prof*(1+side*np.abs(tt[:,0]))/2
                nn = np.stack([-tt[:,1], tt[:,0]], 1)*h[:,None]
                g = np.concatenate([pp+nn, (pp-nn)[::-1]])
                out.addPoly([skia.Point(float(x), float(y)) for x, y in g], True)
                for e in (0,-1): caps.addCircle(float(pp[e][0]), float(pp[e][1]), float(h[e]))
        out.setFillType(skia.PathFillType.kWinding)
        for g in (out, caps): s._draw(g, skia.Paint(AntiAlias=True, Color=col(c or s.ink_col, a)), clip)

    def shape(s, p, c, shade=None, shade_c=None, w=None, spots=()):
        """one flat colour, at most one hard shadow, black spots, then the line."""
        s.fill(p, c)
        if not s.sil:
            if shade is not None: s.fill(shade, shade_c, clip=p)
            for q in spots: s.fill(q, s.ink_col, clip=p)
        s.line(p, w)

    def image(s): return s.surf.makeImageSnapshot()
    def rgb(s): return s.surf.toarray(colorType=skia.kRGBA_8888_ColorType)[:,:,:3]
    def save(s, f): s.image().save(f, skia.kPNG if f.endswith('png') else skia.kJPEG)
