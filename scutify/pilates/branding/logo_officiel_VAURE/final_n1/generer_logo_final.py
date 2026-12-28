"""Logo VAURE final = n° 1 des 100 : (9, 32, joined, joined_bar, round, round, 0.7, None)."""
import importlib.util, os, re, urllib.parse
S = '/tmp/claude-0/-home-user-Jimy/7659988a-c8b4-52f7-804b-1d5b6bb82102/scratchpad/gen100.py'
spec = importlib.util.spec_from_file_location('g', S); g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
P = (9, 32, 'joined', 'joined_floatbar', 'round', 'round', 0.7, None)
OUT = '/home/user/Jimy/scutify/pilates/branding/logo_officiel_VAURE/'
FIN = OUT + 'final_n1/'
os.makedirs(FIN, exist_ok=True)
CHOCO, AQUA, WHITE, BLACK = '#1E1712', '#85CED1', '#FFFFFF', '#000000'

def logo(color):
    return g.logo(*P[:7], None, color=color)

# icône : le E seul, même proportion (traits de 9 sur une hauteur de 100)
def icon(fg, bg=None, round_=False, size=1000):
    k = 4.6  # échelle : le E fait 460 de haut dans un carré de 1000
    t = 9 * k * 1.55; Hh = 100 * k; w = 56 * k
    ox = (size - w) / 2 + 4 * k; oy = (size - Hh) / 2
    bars = [(oy + t/2, w), (oy + Hh/2, w * 0.7), (oy + Hh - t/2, w)]
    r = ''.join(f'<rect x="{ox:.1f}" y="{y - t/2:.1f}" width="{ww:.1f}" height="{t:.1f}"/>' for y, ww in bars)
    back = ''
    if bg:
        back = (f'<circle cx="{size/2}" cy="{size/2}" r="{size/2}" fill="{bg}"/>' if round_ else
                f'<rect width="{size}" height="{size}" rx="{size*0.22 if round_ is None else 0}" fill="{bg}"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" role="img" aria-label="VAURE">{back}<g fill="{fg}">{r}</g></svg>'

files = {
  'vaure-logo-chocolat.svg': logo(CHOCO), 'vaure-logo-blanc.svg': logo(WHITE), 'vaure-logo-noir.svg': logo(BLACK),
  'vaure-logo-aqua.svg': logo(AQUA),
  'vaure-icone-chocolat.svg': icon(CHOCO), 'vaure-icone-blanc.svg': icon(WHITE),
  'vaure-icone-fond-chocolat.svg': icon(WHITE, CHOCO), 'vaure-icone-fond-aqua.svg': icon(CHOCO, AQUA),
  'vaure-icone-instagram.svg': icon(WHITE, CHOCO, round_=True),
  'vaure-favicon.svg': icon(WHITE, CHOCO, round_=None),
}
for n, s in files.items():
    open(FIN + n, 'w').write(s)

# site : couleur = couleur du texte
site = logo('currentColor').replace('<svg ', '<svg class="vaure-logo" style="--vl-h:{{ h }}px;--vl-hm:{{ hm }}px" ', 1)
liquid = ('{%- comment -%}\n  Logo VAURE officiel (n° 1 choisi par Jairo le 06/12) : V A U R dessinés au même trait fin que le E,\n'
          '  lettres reliées, barre du A décollée des jambes (comme le E) ; le E = 3 traits, celui du milieu plus court, rapproché du R.\n'
          '  Fichiers : scutify/pilates/branding/logo_officiel_VAURE/final_n1/. Couleur = couleur du texte.\n{%- endcomment -%}\n'
          '{%- liquid\n  assign h = height | default: 16\n  assign hm = height_mobile | default: 13\n-%}\n' + site +
          '\n<style>.vaure-logo{display:block;height:var(--vl-hm);width:auto;overflow:visible}@media (min-width:750px){.vaure-logo{height:var(--vl-h)}}</style>\n')
open('/home/user/Jimy/scutify/pilates/shopify/snippets/vaure-logo.liquid', 'w').write(liquid)
open(FIN + 'favicon_datauri.txt', 'w').write('data:image/svg+xml,' + urllib.parse.quote(files['vaure-favicon.svg'], safe=" =:/'"))
print('ok')
