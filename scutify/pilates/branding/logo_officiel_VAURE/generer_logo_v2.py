from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import RecordingPen

F = '/tmp/claude-0/-home-user-Jimy/7659988a-c8b4-52f7-804b-1d5b6bb82102/scratchpad/font/InterTight-%d.ttf'

def build(weight=500, gap=0.30, mid=0.72, bar_color=None, optical=True, color='#1E1712'):
    f = TTFont(F % weight); gs = f.getGlyphSet(); cm = f.getBestCmap(); hm = f['hmtx']
    upm = f['head'].unitsPerEm; cap = f['OS/2'].sCapHeight
    # mesures du vrai E (épaisseur de barre, longueur)
    E = cm[ord('E')]; rp = RecordingPen(); gs[E].draw(rp)
    P = [p for op, a in rp.value for p in a]
    t = min(y for x, y in P if y > 1)
    bp = BoundsPen(gs); gs[E].draw(bp); ex0, _, ex1, _ = bp.bounds
    blen = ex1 - ex0
    # lettres placées par leurs contours réels (espacement optique)
    G = gap * upm
    corr = {('V', 'A'): 0.42, ('A', 'U'): 0.86, ('U', 'R'): 1.0, ('R', 'E'): 0.92} if optical else {}
    x = 0; paths = []; prev = None
    for ch in 'VAUR':
        g = cm[ord(ch)]; bp = BoundsPen(gs); gs[g].draw(bp); x0, _, x1, _ = bp.bounds
        if prev is None:
            ox = -x0
        else:
            ox = x - x0 + G * corr.get((prev, ch), 1.0)
        pen = SVGPathPen(gs); gs[g].draw(TransformPen(pen, (1, 0, 0, -1, ox, cap)))
        paths.append(pen.getCommands())
        x = ox + x1; prev = ch
    bx = x + G * corr.get(('R', 'E'), 1.0)
    bars = [(bx, 0, blen), (bx, cap / 2 - t / 2, blen * mid), (bx, cap - t, blen)]
    W = bx + blen
    rects = ''.join(f'<rect x="{a:.1f}" y="{b:.1f}" width="{c:.1f}" height="{t:.1f}"/>' for a, b, c in bars)
    bc = bar_color or color
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {cap}" role="img" aria-label="VAURE">'
            f'<g fill="{color}"><path d="{" ".join(paths)}"/></g><g fill="{bc}">{rects}</g></svg>')

if __name__ == '__main__':
    import json, sys
    out = {
      'B_retouche_500': build(500),
      'C_fin_400': build(400),
      'D_fin_300': build(300, gap=0.32),
      'E_fin_400_E_aqua': build(400, bar_color='#5FB8BC'),
      'E_fin_400_E_aqua_sombre': build(400, bar_color='#85CED1', color='#FFFFFF'),
    }
    json.dump(out, open(sys.argv[1], 'w'))
    print('ok')
