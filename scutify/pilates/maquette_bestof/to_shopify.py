# Convertit la maquette best-of en sections Shopify : python3 to_shopify.py
import re, json, os
SRC=open('src.html').read()
OUT='../shopify_bestof'
for d in ['sections','snippets','templates']: os.makedirs(f'{OUT}/{d}',exist_ok=True)
M='../maquette_accueil/'
LOGO=open(M+'logo_inline.svg').read()
lines=SRC.split('\n')
css=SRC[SRC.index('<style>')+7:SRC.index('</style>')]
js=SRC[SRC.index('<script>\n(function(){')+8:SRC.rindex('</script>')]
# notes de maquette retirées
css=re.sub(r'/\* notes de maquette.*?\.tsrc\{[^}]*\}\n','',css,flags=re.S)
css=css.replace('  .tsrc{bottom:78px;right:8px;font-size:11px;padding:7px 10px}\n','')
# --- découpe par régions
marks=[(m.start(),m.group(1)) for m in re.finditer(r'<!-- (\d+)\. [^>]*-->',SRC)]
end=SRC.index('<!-- tiroir panier -->')
chunks={}
for k,(pos,n) in enumerate(marks):
    nxt=marks[k+1][0] if k+1<len(marks) else end
    chunks[int(n)]=SRC[pos:nxt]
def clean(h):
    h=re.sub(r'<!--.*?-->','',h,flags=re.S)
    h=re.sub(r'</?main[^>]*>\s*','',h)
    h=re.sub(r'\s*<div class="src"[^>]*>.*?</div>','',h)
    return h.strip()
def esc(s): return s.replace('"','\\"')
PAGES={'faq':'/pages/faq','livraison':'/pages/livraison','retours':'/pages/retours','contact':'/pages/contact','histoire':'/pages/pourquoi-vaure','entretien':'/pages/utilisation-et-entretien','suivi':'/pages/suivre-ma-commande'}
ALL='{{ routes.all_products_collection_url }}'
def make(name,html,label,extra_settings=None,pre=''):
    settings=[]; n=[0]
    def img(m):
        n[0]+=1; k=f'image_{n[0]}'; f=m.group(1)
        settings.append({"type":"image_picker","id":k,"label":f"Image {n[0]}"})
        v=f'section.settings.{k}'
        ss=', '.join(f'{{{{ {v} | image_url: width: {w} }}}} {w}w' for w in (400,800,1200,1800))
        return f'{{%- if {v} != blank -%}}src="{{{{ {v} | image_url: width: 1200 }}}}" srcset="{ss}" sizes="(max-width: 749px) 100vw, 50vw" width="{{{{ {v}.width }}}}" height="{{{{ {v}.height }}}}"{{%- else -%}}src="{{{{ \'{f}\' | asset_url }}}}"{{%- endif -%}}'
    html=re.sub(r'src="\{\{A\}\}([^"]+)"',img,html)
    html=re.sub(r'data-i="([^"]+\.webp)"',lambda m:f'data-i="{{{{ \'{m.group(1)}\' | asset_url }}}}"',html)
    # titre principal + premier texte modifiables
    t=re.search(r'<(h1|h2)([^>]*)>(.*?)</\1>',html,re.S)
    if t:
        settings.insert(0,{"type":"inline_richtext","id":"titre","label":"Titre","default":t.group(3).replace('&nbsp;',' ')})
        html=html[:t.start()]+f'<{t.group(1)}{t.group(2)}>{{{{ section.settings.titre }}}}</{t.group(1)}>'+html[t.end():]
    p=re.search(r'<p( class="(?:rv|gr rv|i)")?>(.*?)</p>',html,re.S)
    if p and '<form' not in p.group(2):
        settings.insert(1 if t else 0,{"type":"inline_richtext","id":"texte","label":"Texte","default":re.sub(r'<span>(.*?)</span>',r'\1',p.group(2)).replace('&nbsp;',' ')})
        html=html[:p.start()]+f'<p{p.group(1) or ""}>{{{{ section.settings.texte }}}}</p>'+html[p.end():]
    if extra_settings: settings+=extra_settings
    schema={"name":label,"settings":settings,"presets":[{"name":label}]}
    body=pre+html+'\n\n{% schema %}\n'+json.dumps(schema,ensure_ascii=False,indent=2)+'\n{% endschema %}\n'
    open(f'{OUT}/sections/{name}.liquid','w').write(body)
    return name
order=[]
# 1 annonce
order.append(make('vbo-annonce',clean(chunks[1]),'VAURE annonce'))
# 2 en-tête : liens Shopify, logo, styles communs
h=clean(chunks[2])
h=h.replace('{{LOGO}}','{% render \'vbo-logo\' %}').replace('<a class="logo" href="#"','<a class="logo" href="{{ routes.root_url }}"')
h=h.replace('<a href="#" aria-label="Rechercher" id="brch"','<a href="{{ routes.search_url }}" aria-label="Rechercher" id="brch"')
h=h.replace('<form action="#" role="search" id="rchf">','<form action="{{ routes.search_url }}" method="get" role="search" id="rchf"><input type="hidden" name="type" value="product">')
K={'Le cercle':'anneau magic circle debuter','Les 3 bandes':'elastique resistance debuter','La brique':'bloc yoga debuter','Le petit ballon':'balle debuter','La planche 7 en 1':'board reformer resistance corde'}
RP=[('Le cercle','38 cm, deux poignées','vaure-photo-piece-cercle.webp'),('Les 3 bandes','Légère, moyenne, forte','vaure-photo-piece-bandes.webp'),('La brique','22,8 × 15,2 × 7,2 cm, 180 g','vaure-photo-piece-brique.webp'),('Le petit ballon','25 cm, tube de gonflage inclus','vaure-photo-piece-ballon.webp'),('La planche 7 en 1','52 × 41 × 11,5 cm','vaure-photo-piece-planche-rose.webp')]
rech=''.join(f'''<a class="ri" href="{{{{ routes.search_url }}}}?type=product&amp;q={n.split()[1] if n.startswith('La planche') else n.split()[-1]}" data-k="{K[n]}"><div class="ph"><img src="{{{{ '{i}' | asset_url }}}}" alt="" loading="lazy"></div><span><b>{n}</b><small>{d}</small><small>{'119&nbsp;€' if 'planche' in n else 'Prix à venir'}</small></span></a>''' for n,d,i in RP)
h=h.replace('{{RECH}}',rech)
h=h.replace('<a href="#" aria-label="Mon compte">','<a href="{{ routes.account_url }}" aria-label="Mon compte">')
h=h.replace('<button type="button" class="opa" aria-label="Panier">','<a href="{{ routes.cart_url }}" aria-label="Panier">').replace('<span class="nb">0</span></button>','<span class="nb">{{ cart.item_count }}</span></a>')
h=h.replace('href="#fondateur">Notre histoire',f'href="{PAGES["histoire"]}">Notre histoire').replace('href="#journal">Journal','href="{{ routes.blogs_url }}">Journal')
h=h.replace('{{MEGA}}','{% render \'vbo-cartes\', mode: \'mega\', collection: section.settings.collection %}')
h=h.replace('<a class="lien" href="#collection">Tout voir</a>',f'<a class="lien" href="{ALL}">Tout voir</a>')
order.append(make('vbo-entete',h,'VAURE en-tête',[{"type":"collection","id":"collection","label":"Collection du menu"}],pre="{% render 'vbo-base' %}\n"))
# 3 ouverture : vidéo + carte planche
h=clean(chunks[3])
h=re.sub(r'<video.*?</video>','''{%- if section.settings.video != blank -%}{{ section.settings.video | video_tag: autoplay: true, loop: true, muted: true, playsinline: true, controls: false, image_size: '2000x' }}{%- else -%}<img class="po" src="{{ 'vaure-studio-poster.jpg' | asset_url }}" alt="" fetchpriority="high">{%- endif -%}''',h,flags=re.S)
h=re.sub(r'<button type="button" class="add"[^>]*>Ajouter</button>',"{% render 'vbo-ajout', produit: section.settings.produit, label: 'Ajouter', cls: '' %}",h)
h=h.replace('<span>119&nbsp;€</span>','<span>{% if section.settings.produit != blank %}{{ section.settings.produit.price | money }}{% else %}119&nbsp;€{% endif %}</span>')
order.append(make('vbo-ouverture',h,'VAURE ouverture',[{"type":"video","id":"video","label":"Vidéo de fond"},{"type":"product","id":"produit","label":"Produit de la carte (planche)"}]))
order.append(make('vbo-garanties',clean(chunks[4]),'VAURE garanties'))
h=clean(chunks[5]).replace('href="#fondateur"',f'href="{PAGES["histoire"]}"')
order.append(make('vbo-manifeste',h,'VAURE manifeste'))
order.append(make('vbo-chiffre',clean(chunks[6]),'VAURE chiffre'))
h=clean(chunks[7]).replace('{{GRID}}',"{% render 'vbo-cartes', mode: 'grille', collection: section.settings.collection %}")
order.append(make('vbo-collection',h,'VAURE collection',[{"type":"collection","id":"collection","label":"Collection (sinon les 5 accessoires)"}]))
h=clean(chunks[8]).replace('href="#collection"',f'href="{ALL}"')
order.append(make('vbo-pour-qui',h,'VAURE pour qui'))
order.append(make('vbo-etapes',clean(chunks[9]),'VAURE étapes'))
h=clean(chunks[10])
h=re.sub(r'<button class="btn cl add"[^>]*>Ajouter au panier</button>',"{% render 'vbo-ajout', produit: section.settings.produit, label: 'Ajouter au panier', cls: 'btn cl', id: 'unadd' %}",h)
h=h.replace('<div class="px rv">119&nbsp;€</div>','<div class="px rv">{% if section.settings.produit != blank %}{{ section.settings.produit.price | money }}{% else %}119&nbsp;€{% endif %}</div>')
order.append(make('vbo-planche',h,'VAURE planche à la une',[{"type":"product","id":"produit","label":"Produit (planche)"}]))
order.append(make('vbo-fondateur',clean(chunks[11]),'VAURE fondateur'))
# 12 avis : pas d'avis d'exemple sur Shopify
h=clean(chunks[12])
h=re.sub(r'<div class="note">.*?</span></div><span class="ex">.*?</span>','',h,flags=re.S)
h=re.sub(r'<div class="car" id="car">.*?</div>\s*<div class="nav">.*?</div>','<p class="vide" style="color:var(--doux);font-size:17px;max-width:34em">Les premiers avis seront publiés ici après les premières commandes. Ils viendront tous de clientes qui ont commandé, sans modification.</p>',h,flags=re.S)
order.append(make('vbo-avis',h,'VAURE avis'))
h=clean(chunks[13]).replace('<a class="btn ln" href="#"',f'<a class="btn ln" href="{PAGES["contact"]}"')
order.append(make('vbo-faq',h,'VAURE FAQ'))
h=clean(chunks[14]).replace('<a class="lien" href="#">Tous les articles</a>','<a class="lien" href="{{ routes.blogs_url }}">Tous les articles</a>').replace('<a class="rv" href="#">','<a class="rv" href="{{ routes.blogs_url }}">')
order.append(make('vbo-journal',h,'VAURE journal'))
h=clean(chunks[15]).replace('href="#"','href="{{ section.settings.lien | default: \'#\' }}"')
order.append(make('vbo-instagram',h,'VAURE Instagram',[{"type":"url","id":"lien","label":"Lien Instagram"}]))
# 16 newsletter + pied de page
h=clean(chunks[16])
h=re.sub(r'<form id="nlf">(.*?)</form>',lambda m:"{% form 'customer', id: 'nlf' %}<input type=\"hidden\" name=\"contact[tags]\" value=\"newsletter\">"+m.group(1).replace('type="email"','type="email" name="contact[email]"')+"{% endform %}",h,flags=re.S)
h=h.replace('<p class="ok" id="nlok">Merci, c\'est noté.</p>','{% if form.posted_successfully? %}<p class="ok" style="display:block">Merci, c\'est noté.</p>{% endif %}')
h=h.replace('{% form \'customer\', id: \'nlf\' %}','{% form \'customer\', id: \'nlf\' %}').replace('{% endform %}</div>','{% if form.posted_successfully? %}<p class="ok" style="display:block">Merci, c\'est noté.</p>{% endif %}{% endform %}</div>',1) if False else h
h=h.replace('{{LOGO}}',"{% render 'vbo-logo' %}")
links={'Le cercle':ALL,'Les 3 bandes':ALL,'La brique':ALL,'Le petit ballon':ALL,'La planche 7 en 1':ALL,'Suivre ma commande':PAGES['suivi'],'Livraison':PAGES['livraison'],'Retours':PAGES['retours'],'FAQ':PAGES['faq'],'Mon compte':'{{ routes.account_url }}','Notre histoire':PAGES['histoire'],'Le journal':'{{ routes.blogs_url }}','Utilisation et entretien':PAGES['entretien'],'Mentions légales':'/pages/mentions-legales','CGV':'/pages/cgv','Confidentialité':'{{ shop.privacy_policy.url | default: "/policies/privacy-policy" }}','Cookies':'{{ shop.privacy_policy.url | default: "/policies/privacy-policy" }}'}
for k,v in links.items(): h=h.replace(f'<a href="#">{k}</a>',f'<a href="{v}">{k}</a>')
h=h.replace('<a class="btn cl" href="#">Contact</a>',f'<a class="btn cl" href="{PAGES["contact"]}">Contact</a>')
h=h.replace('<a href="#" aria-label="Instagram">','<a href="{{ section.settings.instagram | default: \'#\' }}" aria-label="Instagram">').replace('<a href="#" aria-label="TikTok">','<a href="{{ section.settings.tiktok | default: \'#\' }}" aria-label="TikTok">').replace('<a href="#" aria-label="Pinterest">','<a href="{{ section.settings.pinterest | default: \'#\' }}" aria-label="Pinterest">')
h=h.replace('© 2026 VAURE','© {{ \'now\' | date: \'%Y\' }} VAURE')
order.append(make('vbo-pied',h,'VAURE pied de page',[{"type":"url","id":"instagram","label":"Instagram"},{"type":"url","id":"tiktok","label":"TikTok"},{"type":"url","id":"pinterest","label":"Pinterest"}]))
# --- snippets
open(f'{OUT}/snippets/vbo-logo.liquid','w').write(LOGO)
# JS : retire le faux panier et les notes, garde le reste
js2=js
js2=re.sub(r"// notes de maquette\n.*?\n",'',js2)
js2=re.sub(r"// panier\n.*?// barre mobile",'// barre mobile',js2,flags=re.S)
js2=js2.replace("var A='{{A}}';","").replace("img.src=A+b.dataset.i","img.src=b.dataset.i")
js2=js2.replace("add.dataset.i=b.dataset.i;add.dataset.c=b.dataset.c","var v=document.querySelector('#unadd [name=id]');if(v&&window.VBO_VAR&&VBO_VAR[b.dataset.c])v.value=VBO_VAR[b.dataset.c]")
js2=js2.replace("document.getElementById('nlf').onsubmit=function(e){e.preventDefault();document.getElementById('nlok').style.display='block'};\n","")
js2=js2.replace("var hero=document.querySelector('.hero'),mb=document.getElementById('mb');new IntersectionObserver","var hero=document.querySelector('.hero'),mb=document.getElementById('mb');if(hero&&mb)new IntersectionObserver")
js2=js2.replace("var t=document.getElementById('tsrc');","")
js2=js2.replace("var car=document.getElementById('car');document","var car=document.getElementById('car');if(car)document")
js2=js2.replace("var cs=document.querySelectorAll('.cl2 button'),img=document.getElementById('unimg'),add=document.getElementById('unadd');","var cs=document.querySelectorAll('.cl2 button'),img=document.getElementById('unimg');")
js2=js2.replace("document.querySelector('.burg').onclick","var bg=document.querySelector('.burg');if(bg)bg.onclick")
js2=js2.replace("document.getElementById('bmega').onclick","var bm=document.getElementById('bmega');if(bm)bm.onclick")
base='''<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Jost:wght@300;400;500&display=swap" rel="stylesheet">
<style>
.shopify-section-group-header-group,.shopify-section-group-footer-group,#shopify-section-header,#shopify-section-footer{display:none!important}
{% raw %}'''+css+'''{% endraw %}
.pc .qa form,.fc form{display:contents}
</style>
<script>{% raw %}document.addEventListener('DOMContentLoaded',function(){'''+js2.replace('(function(){','',1).rstrip().rstrip(')();').rstrip('}')+'''});{% endraw %}</script>
'''
open(f'{OUT}/snippets/vbo-base.liquid','w').write(base)
# bouton d'ajout : vrai panier si un produit est choisi, sinon lien vers la boutique
open(f'{OUT}/snippets/vbo-ajout.liquid','w').write('''{%- comment -%} produit, label, cls, id {%- endcomment -%}
{%- if produit != blank -%}
<form action="{{ routes.cart_add_url }}" method="post"{% if id %} id="{{ id }}"{% endif %} style="display:inline">
  <input type="hidden" name="id" value="{{ produit.selected_or_first_available_variant.id }}">
  <input type="hidden" name="return_to" value="{{ routes.cart_url }}">
  <button type="submit" class="{{ cls }}"{% unless produit.available %} disabled{% endunless %}>{% if produit.available %}{{ label }}{% else %}Bientôt disponible{% endif %}</button>
</form>
<script>window.VBO_VAR=window.VBO_VAR||{};{% for v in produit.variants %}VBO_VAR[{{ v.title | json }}]={{ v.id }};{% endfor %}</script>
{%- else -%}
<a class="{{ cls }}" href="{{ routes.all_products_collection_url }}" style="display:inline-flex;align-items:center;justify-content:center;background:var(--bleu);color:#fff;padding:9px 13px;font-size:11px;letter-spacing:.14em;text-transform:uppercase">{{ label }}</a>
{%- endif -%}
''')
# cartes produits : collection choisie ou les 5 accessoires (statiques)
P=[('Le cercle','38 cm, deux poignées','vaure-photo-piece-cercle.webp','debut',''),('Les 3 bandes','Légère, moyenne, forte','vaure-photo-piece-bandes.webp','force',''),('La brique','22,8 × 15,2 × 7,2 cm, 180 g','vaure-photo-piece-brique.webp','debut',''),('Le petit ballon','25 cm, tube de gonflage inclus','vaure-photo-piece-ballon.webp','debut force',''),('La planche 7 en 1','52 × 41 × 11,5 cm','vaure-photo-piece-planche-rose.webp','planche force','vaure-photo-planche-salon.webp')]
stat_grid=''.join(f'''<div class="pc rv" data-f="{f}"><div class="im"><a href="{ALL}" class="ph">{'<span class="bd">Nouveau</span>' if 'planche' in f else ''}<img src="{{{{ '{i}' | asset_url }}}}" alt="{n}" loading="lazy">{f'<img class="b2" src="{{{{ {chr(39)}{i2}{chr(39)} | asset_url }}}}" alt="" loading="lazy">' if i2 else ''}</a></div><h3>{n}</h3><div class="d">{d}</div><div class="pr">{'<span>119&nbsp;€</span>' if 'planche' in f else '<span style="color:var(--doux)">Prix à venir</span>'}</div></div>''' for n,d,i,f,i2 in P)
stat_mega=''.join(f'''<a class="pr" href="{ALL}"><div class="ph"><img src="{{{{ '{i}' | asset_url }}}}" alt="" loading="lazy"></div><b>{n}</b><span>{'119 €' if 'planche' in f else 'Prix à venir'}</span></a>''' for n,d,i,f,i2 in P)
open(f'{OUT}/snippets/vbo-cartes.liquid','w').write('''{%- comment -%} mode: 'grille' ou 'mega', collection {%- endcomment -%}
{%- assign nb = 0 -%}{%- if collection != blank -%}{%- assign nb = collection.products_count | default: 0 -%}{%- endif -%}
{%- if nb > 0 -%}
  {%- for p in collection.products limit: 5 -%}
    {%- if mode == 'mega' -%}
<a class="pr" href="{{ p.url }}"><div class="ph">{{ p.featured_image | image_url: width: 500 | image_tag: loading: 'lazy', alt: p.title }}</div><b>{{ p.title }}</b><span>{{ p.price | money }}</span></a>
    {%- else -%}
<div class="pc rv" data-f="tout"><div class="im"><a href="{{ p.url }}" class="ph">{{ p.featured_image | image_url: width: 700 | image_tag: loading: 'lazy', alt: p.title }}{% if p.images[1] %}{{ p.images[1] | image_url: width: 700 | image_tag: loading: 'lazy', alt: '', class: 'b2' }}{% endif %}</a>{% render 'vbo-ajout', produit: p, label: 'Ajouter au panier', cls: 'qa' %}</div><h3>{{ p.title }}</h3><div class="pr"><span>{{ p.price | money }}</span></div></div>
    {%- endif -%}
  {%- endfor -%}
{%- else -%}
  {%- if mode == 'mega' -%}'''+stat_mega+'''{%- else -%}'''+stat_grid+'''{%- endif -%}
{%- endif -%}
''')
# template
tpl={"sections":{o:{"type":o,"settings":{}} for o in order},"order":order}
open(f'{OUT}/templates/index.json','w').write(json.dumps(tpl,ensure_ascii=False,indent=2))
# liste des fichiers images à envoyer dans assets/
imgs=sorted(set(re.findall(r"'([a-z0-9-]+\.(?:webp|jpg))' \| asset_url",open(f'{OUT}/snippets/vbo-cartes.liquid').read()+''.join(open(f'{OUT}/sections/{o}.liquid').read() for o in order))))
open(f'{OUT}/assets_a_envoyer.txt','w').write('\n'.join(imgs)+'\n')
print(order); print(len(imgs),'images')
