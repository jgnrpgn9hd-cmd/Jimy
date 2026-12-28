"""Logo VAURE géométrique : les 5 lettres dessinées avec la même règle que le E en trois traits
(même épaisseur de trait, bouts coupés net, hauteur 100)."""
import math, json, sys

def logo(t=12, gap=30, mid=0.70, color='#1E1712', ecolor=None, aw=78, crossbar=True, uid='v', egap=0.95):
    H = 100.0
    h = t / 2
    parts = []
    x = 0.0
    # V : deux diagonales, coupées net en haut (clip sur la hauteur)
    vw = aw
    parts.append(f'<path d="M{x+h:.2f} {-20} L{x+vw/2:.2f} {H-h*0.9:.2f} L{x+vw-h:.2f} {-20}" fill="none" stroke-linejoin="miter" stroke-miterlimit="10"/>')
    x += vw + gap * 0.55   # V et A : diagonales face à face, on rapproche
    # A : deux diagonales coupées net en bas + barre comme celle du E
    parts.append(f'<path d="M{x+h:.2f} {H+20} L{x+aw/2:.2f} {h*0.9:.2f} L{x+aw-h:.2f} {H+20}" fill="none" stroke-linejoin="miter" stroke-miterlimit="10"/>')
    if crossbar:
        yb = 64
        # longueur de la barre = écart entre les jambes à cette hauteur
        k = (aw/2 - h) / (H - h*0.9 + 20)
        dx = (yb - h*0.9) * k
        parts.append(f'<path d="M{x+aw/2-dx:.2f} {yb} L{x+aw/2+dx:.2f} {yb}" fill="none"/>')
    x += aw + gap * 0.85
    # U : deux montants + arrondi en bas
    uw = 66; r = (uw - t) / 2
    parts.append(f'<path d="M{x+h:.2f} {-20} L{x+h:.2f} {H-h-r:.2f} A{r:.2f} {r:.2f} 0 0 0 {x+uw-h:.2f} {H-h-r:.2f} L{x+uw-h:.2f} {-20}" fill="none"/>')
    x += uw + gap
    # R : fût + boucle + jambe
    rw = 62; br = 24  # rayon de la boucle
    top = h; mid_y = 56
    rr = (mid_y - top) / 2
    parts.append(f'<path d="M{x+h:.2f} {H+20} L{x+h:.2f} {top:.2f} L{x+rw-h-rr:.2f} {top:.2f} A{rr:.2f} {rr:.2f} 0 0 1 {x+rw-h-rr:.2f} {mid_y:.2f} L{x+h:.2f} {mid_y:.2f}" fill="none" stroke-linejoin="miter"/>')
    parts.append(f'<path d="M{x+rw*0.48:.2f} {mid_y:.2f} L{x+rw-h+2:.2f} {H+12:.2f}" fill="none"/>')
    x += rw + gap * egap
    # E : trois traits, celui du milieu plus court
    ew = 58
    bars = f'<path d="M{x:.2f} {h:.2f} H{x+ew:.2f} M{x:.2f} {H/2:.2f} H{x+ew*mid:.2f} M{x:.2f} {H-h:.2f} H{x+ew:.2f}" fill="none" stroke="{ecolor or color}"/>'
    W = x + ew
    cid = f'c{uid}'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.1f} {H:.0f}" role="img" aria-label="VAURE">'
            f'<defs><clipPath id="{cid}"><rect x="-5" y="0" width="{W+10:.1f}" height="{H:.0f}"/></clipPath></defs>'
            f'<g clip-path="url(#{cid})" stroke="{color}" stroke-width="{t}" stroke-linecap="butt">{"".join(parts)}{bars}</g></svg>')

if __name__ == '__main__':
    out = {
      'G1_normal': logo(12, uid='a'),
      'G2_fin': logo(9, uid='b'),
      'G3_fin_sans_barre_A': logo(9, crossbar=False, uid='c'),
      'G4_fin_E_aqua': logo(9, ecolor='#5FB8BC', uid='d'),
    }
    json.dump(out, open(sys.argv[1], 'w')); print('ok')
