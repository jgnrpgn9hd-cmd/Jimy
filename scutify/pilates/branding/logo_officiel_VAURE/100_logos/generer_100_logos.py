"""100 variantes du logo VAURE, lettre par lettre (styles reliés / en traits séparés)."""
import math, random, json, sys, itertools

H = 100.0

def poly(pts, col=None):
    d = 'M' + ' L'.join(f'{x:.2f} {y:.2f}' for x, y in pts) + ' Z'
    return f'<path d="{d}"' + (f' fill="{col}"' if col else '') + '/>'

def bh(x1, x2, yc, t, col=None): return poly([(x1, yc-t/2), (x2, yc-t/2), (x2, yc+t/2), (x1, yc+t/2)], col)
def bv(xc, y1, y2, t): return poly([(xc-t/2, y1), (xc+t/2, y1), (xc+t/2, y2), (xc-t/2, y2)])
def bd(xt, yt, xb, yb, t):
    a = (t/2) / math.cos(math.atan2(abs(xb-xt), abs(yb-yt)))
    return poly([(xt-a, yt), (xt+a, yt), (xb+a, yb), (xb-a, yb)])
def half_w(w, t):
    return (t/2) / math.cos(math.atan2(w/2, H))

def V(x, t, s, st):
    w = 74; cx = x + w/2; a = half_w(w, t)
    g = 0 if st == 'joined' else s/2 + a
    return [bd(x+a, 0, cx-g, H, t), bd(x+w-a, 0, cx+g, H, t)], w

def A(x, t, s, st):
    w = 74; cx = x + w/2; a = half_w(w, t)
    split = st.startswith('split'); g = s/2 + a if split else 0
    out = [bd(cx-g, 0, x+a, H, t), bd(cx+g, 0, x+w-a, H, t)]
    yb = 64; f = yb / H
    li = (cx-g) + ((x+a) - (cx-g)) * f + a        # bord intérieur de la jambe gauche à la hauteur de la barre
    ri = (cx+g) + ((x+w-a) - (cx+g)) * f - a      # bord intérieur de la jambe droite
    if st.endswith('floatbar'):
        out.append(bh(li + s, ri - s, yb, t))          # barre décollée des jambes, comme le E
    elif st.endswith('bar'):
        out.append(bh(li + (s if split else 0), ri - (s if split else 0), yb, t))
    elif st.endswith('dot'):
        out.append(f'<circle cx="{cx:.2f}" cy="{yb+4:.2f}" r="{t*0.75:.2f}"/>')
    return out, w

def U(x, t, s, st):
    w = 60
    if st == 'round':
        r = (w - t)/2; cy = H - t/2 - r
        return [bv(x+t/2, 0, cy, t), bv(x+w-t/2, 0, cy, t),
                f'<path d="M{x+t/2:.2f} {cy:.2f} A{r:.2f} {r:.2f} 0 0 0 {x+w-t/2:.2f} {cy:.2f}" fill="none" stroke-width="{t}" stroke="currentColor"/>'], w
    if st == 'square':
        return [bv(x+t/2, 0, H, t), bv(x+w-t/2, 0, H, t), bh(x, x+w, H-t/2, t)], w
    return [bv(x+t/2, 0, H-t-s, t), bv(x+w-t/2, 0, H-t-s, t), bh(x, x+w, H-t/2, t)], w

def R(x, t, s, st):
    w = 58; ym = 54; a = half_w(w, t)
    leg = bd(x + w*0.48 + (s if st == 'split' else 0), ym + (t/2 + s if st == 'split' else 0), x + w - a, H, t)
    if st == 'round':
        rr = (ym - t/2) / 2; cxr = x + w - t/2 - rr
        bowl = (f'<path d="M{x+t/2:.2f} {t/2:.2f} H{cxr:.2f} A{rr:.2f} {rr:.2f} 0 0 1 {cxr:.2f} {ym:.2f} H{x+t/2:.2f}" '
                f'fill="none" stroke-width="{t}" stroke="currentColor"/>')
        return [bv(x+t/2, 0, H, t), bowl, leg], w
    if st == 'square':
        return [bv(x+t/2, 0, H, t), bh(x, x+w, t/2, t), bv(x+w-t/2, 0, ym+t/2, t), bh(x, x+w, ym, t), leg], w
    return [bv(x+t/2, 0, H, t), bh(x+t+s, x+w-t-s, t/2, t), bv(x+w-t/2, t+s, ym-t/2-s, t), bh(x+t+s, x+w-t-s, ym, t), leg], w

def E(x, t, mid, col):
    w = 56
    return [bh(x, x+w, t/2, t, col), bh(x, x+w*mid, H/2, t, col), bh(x, x+w, H-t/2, t, col)], w

def logo(t, gap, vs, as_, us, rs, mid, ecol, color='#1E1712'):
    s = t * 0.8
    parts = []; x = 0
    p, w = V(x, t, s, vs); parts += p; x += w + gap * (0.45 if vs == 'joined' and as_.startswith('joined') else 0.55)
    p, w = A(x, t, s, as_); parts += p; x += w + gap * 0.85
    p, w = U(x, t, s, us); parts += p; x += w + gap
    p, w = R(x, t, s, rs); parts += p; x += w + gap * 0.55
    p, w = E(x, t, mid, ecol); parts += p; x += w
    body = "".join(parts).replace('stroke="currentColor"', f'stroke="{color}"')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-2 0 {x+4:.1f} {H:.0f}" role="img" aria-label="VAURE">'
            f'<g fill="{color}">{body}</g></svg>')

if __name__ == '__main__':
    random.seed(7)
    combos = list(itertools.product([7, 9, 12, 15], [24, 32, 42], ['joined', 'split'],
                                    ['joined_bar', 'joined_nobar', 'split_bar', 'split_nobar', 'joined_dot'],
                                    ['round', 'square', 'split'], ['round', 'square', 'split'],
                                    [0.55, 0.7, 1.0], [None, '#5FB8BC']))
    random.shuffle(combos)
    # en tête : quelques versions repères (logo D, tout en traits)
    picks = [(9, 32, 'joined', 'joined_bar', 'round', 'round', 0.7, None),
             (9, 32, 'split', 'split_bar', 'split', 'split', 0.7, None),
             (12, 32, 'joined', 'joined_bar', 'round', 'round', 0.7, '#5FB8BC')]
    seen = set(picks)
    # équilibre : une variété d'épaisseurs et de styles
    for c in combos:
        if len(picks) >= 100: break
        key = (c[0], c[2], c[3], c[4], c[5])
        if key in {(p[0], p[2], p[3], p[4], p[5]) for p in picks}: continue
        picks.append(c)
    out = []
    for i, c in enumerate(picks, 1):
        out.append({'n': i, 'params': c, 'svg': logo(*c)})
    json.dump(out, open(sys.argv[1], 'w'))
    print(len(out))
