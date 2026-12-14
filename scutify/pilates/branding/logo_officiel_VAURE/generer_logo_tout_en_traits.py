"""Logo VAURE « tout en traits » : chaque lettre est faite de traits droits séparés, comme le E.
Chaque trait est un polygone coupé à l'horizontale (haut et bas), même épaisseur partout."""
import math, json, sys

def bar_h(x1, x2, yc, t):           # trait horizontal
    return [(x1, yc - t/2), (x2, yc - t/2), (x2, yc + t/2), (x1, yc + t/2)]

def bar_v(xc, y1, y2, t):           # trait vertical
    return [(xc - t/2, y1), (xc + t/2, y1), (xc + t/2, y2), (xc - t/2, y2)]

def bar_d(xt, yt, xb, yb, t):       # diagonale, coupée net en haut et en bas
    ang = math.atan2(abs(xb - xt), abs(yb - yt))
    a = (t / 2) / math.cos(ang)     # demi-largeur horizontale
    return [(xt - a, yt), (xt + a, yt), (xb + a, yb), (xb - a, yb)]

def logo(t=10, s=None, gap=32, color='#1E1712', ecolor=None, mid=0.70, crossbar=True):
    H = 100.0; s = t * 0.75 if s is None else s
    P = []; x = 0.0
    # V : deux diagonales, séparées en bas
    vw = 74; cx = x + vw/2
    a = (t/2) / math.cos(math.atan2(vw/2, H))
    P += [(bar_d(x + a, 0, cx - s/2 - a, H, t), None), (bar_d(x + vw - a, 0, cx + s/2 + a, H, t), None)]
    x += vw + gap * 0.45
    # A : deux diagonales, séparées en haut, + trait du milieu
    aw = 74; cx = x + aw/2
    P += [(bar_d(cx - s/2 - a, 0, x + a, H, t), None), (bar_d(cx + s/2 + a, 0, x + aw - a, H, t), None)]
    if crossbar:
        yb = 64; frac = yb / H
        inner_l = (cx - s/2) + (x - (cx - s/2)) * frac + a   # bord intérieur de la jambe gauche
        inner_r = (cx + s/2) + ((x + aw) - (cx + s/2)) * frac - a
        P += [(bar_h(inner_l + s, inner_r - s, yb, t), None)]
    x += aw + gap * 0.8
    # U : deux montants + trait du bas, séparés
    uw = 60
    P += [(bar_v(x + t/2, 0, H - t - s, t), None), (bar_v(x + uw - t/2, 0, H - t - s, t), None), (bar_h(x, x + uw, H - t/2, t), None)]
    x += uw + gap
    # R : fût entier ; haut, côté et milieu de la boucle séparés du fût ; jambe en diagonale
    rw = 58; ym = 54
    P += [(bar_v(x + t/2, 0, H, t), None),
          (bar_h(x + t + s, x + rw - t - s, t/2, t), None),
          (bar_v(x + rw - t/2, t + s, ym - t/2 - s, t), None),
          (bar_h(x + t + s, x + rw - t - s, ym, t), None),
          (bar_d(x + rw*0.50, ym + t/2 + s, x + rw - a, H, t), None)]
    x += rw + gap * 0.95
    # E : trois traits, celui du milieu plus court
    ew = 56
    P += [(bar_h(x, x + ew, t/2, t), ecolor), (bar_h(x, x + ew*mid, H/2, t), ecolor), (bar_h(x, x + ew, H - t/2, t), ecolor)]
    W = x + ew
    body = ''.join('<path d="M' + ' L'.join(f'{px:.2f} {py:.2f}' for px, py in poly) + ' Z"' + (f' fill="{c}"' if c else '') + '/>' for poly, c in P)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.1f} {H:.0f}" role="img" aria-label="VAURE">'
            f'<g fill="{color}">{body}</g></svg>')

if __name__ == '__main__':
    json.dump({'fin': logo(9), 'normal': logo(12), 'fin_E_aqua': logo(9, ecolor='#5FB8BC')}, open(sys.argv[1], 'w')); print('ok')
