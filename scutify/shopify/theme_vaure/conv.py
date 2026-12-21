# Convertit la maquette VAURE (scutify/pilates/maquette_accueil) en fichiers de thème Shopify.
# Sorties : assets/vaure.css (accueil), assets/vaure-pp.css (fiches), layout/vaure.liquid,
# sections/vaure-home.liquid, sections/vaure-product.liquid, snippets/vp-<handle>.liquid,
# templates/index.json, templates/product.json
import re,os,json,glob
M=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../pilates/maquette_accueil')
OUT=os.path.dirname(os.path.abspath(__file__))
CDN='https://cdn.shopify.com/s/files/1/1111/4142/1393/files/'
PH={'barre':'barre-ondulee'}
MAP={'index.html':'/','collection.html':'/collections/all','panier.html':'/cart','commande.html':'/cart',
'compte.html':'/account','recherche.html':'/search','cgv.html':'/policies/terms-of-service',
'confidentialite.html':'/policies/privacy-policy','livraison.html':'/policies/shipping-policy',
'retours.html':'/policies/refund-policy','mentions.html':'/policies/legal-notice',
'contact.html':'/pages/contact','faq.html':'/pages/faq','histoire.html':'/pages/histoire','journal.html':'/pages/journal',
'article.html':'/pages/article','produit.html':'/collections/all',
'charges.html':'/pages/charges','sol.html':'/pages/sol','essentiels.html':'/pages/essentiels','coffrets.html':'/pages/coffrets','composer.html':'/pages/composer','comparer.html':'/pages/comparer'}
def liens(s):
    s=s.replace('../shopify/assets/',CDN)
    s=re.sub(r'produit-([a-z]+)\.html',lambda m:'/products/'+PH.get(m.group(1),m.group(1)),s)
    for a,b in MAP.items():
        s=re.sub(r'(["\'])'+re.escape(a)+r'(#[^"\']*)?\1',lambda m:m.group(1)+b+(m.group(2) or '')+m.group(1),s)
    s=s.replace('<a class="btn" href="/cart">Commander</a>','<a class="btn" href="/checkout" data-vco>Commander</a>')
    return s
def coupe(path):
    s=liens(open(path).read())
    hb=s.find('<body');head=s[:hb]
    css='\n'.join(m.group(1) for m in re.finditer(r'<style[^>]*>(.*?)</style>',head,re.S))
    css=re.sub(r'/\*.*?\*/','',css,flags=re.S);css=re.sub(r'\s*\n\s*','\n',css).strip()
    body=s[hb:s.rfind('</body>')];body=body[body.find('>')+1:]
    assert '<style' not in body and '{{' not in body and '{%' not in body
    return css,body
def ecrire(p,t):
    if p.endswith(('.liquid','.css')): t=t.replace('.webp','.webp?v=2112')  # force la nouvelle version des photos sur le CDN
    os.makedirs(os.path.dirname(OUT+'/'+p),exist_ok=True);open(OUT+'/'+p,'w').write(t)

# passage en caisse : table des variantes construite par Liquid, comparée aux choix du tiroir
CAISSE='''<script id="vaureshop">window.VV={ {%- for p in collections.all.products -%}{%- for v in p.variants -%}"{{ p.handle }}|{{ v.options | join: '|' | downcase | remove: ' ' | remove: '-' }}":{{ v.id }},{%- endfor -%}{%- endfor -%}"_":0};
(function(){var AL={barre:'barre-ondulee'};
function nz(t){return (t||'').toLowerCase().replace(/[\\s-]/g,'')}
function id(k){var i=k.indexOf('-'),h=k.slice(0,i),c=k.slice(i+1);h=AL[h]||h;
var vs=c?c.split(',').map(nz).filter(Boolean).sort():[],seul=null,n=0;
for(var key in window.VV){var p=key.split('|');if(p[0]!==h)continue;n++;seul=window.VV[key];
var o=p.slice(1).filter(function(x){return x&&x!=='defaulttitle'}).sort();if(o.join('|')===vs.join('|'))return window.VV[key]}
return n===1?seul:null}
function go(e){var a=e.target.closest('[data-vco]');if(!a)return;e.preventDefault();
var P=[];try{P=JSON.parse(localStorage.getItem('vaure_panier'))||[]}catch(x){}
var it=[],man=[];P.forEach(function(x){var v=id(x.k);if(v)it.push({id:v,quantity:x.q});else man.push(x.n)});
if(man.length){alert('Cet article n\\u2019est plus disponible : '+man.join(', ')+'. Retirez-le du panier pour continuer.');return}
if(!it.length){location.href='/collections/all';return}
fetch('/cart/clear.js',{method:'POST'}).then(function(){return fetch('/cart/add.js',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({items:it})})})
.then(function(r){if(!r.ok)throw 0;location.href='/checkout'}).catch(function(){alert('Un souci est survenu. Merci de réessayer dans un instant.')})}
document.addEventListener('click',go)})();</script>'''

icon=re.search(r'<link rel="icon"[^>]+>',open(M+'/index.html').read()).group(0)
ecrire('layout/vaure.liquid','''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{{ page_title }}{% unless page_title contains shop.name %} – {{ shop.name }}{% endunless %}</title>
{%- if page_description %}<meta name="description" content="{{ page_description | escape }}">{% endif %}
<link rel="canonical" href="{{ canonical_url }}">
'''+icon+'''
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Jost:wght@300;400;500&display=swap" rel="stylesheet">
<script>document.documentElement.classList.add("mo")</script>
{%- if template.name == 'index' -%}{{ 'vaure.css' | asset_url | stylesheet_tag }}{%- elsif template.name == 'product' -%}{{ 'vaure-pp.css' | asset_url | stylesheet_tag }}{%- else -%}{{ 'vaure-col.css' | asset_url | stylesheet_tag }}{%- endif %}
{{ content_for_header }}
</head>
<body class="{% if template.name == 'index' %}home{% elsif template.name == 'product' %}pp{% endif %}">
{{ content_for_layout }}
'''+CAISSE+'''
</body>
</html>
''')
SCH=lambda n:'\n{% schema %}\n{"name":"'+n+'","tag":"div","class":"vaure-sec"}\n{% endschema %}\n'
css,body=coupe(M+'/index.html')
ecrire('assets/vaure.css',css)
ecrire('sections/vaure-home.liquid',body+SCH('Accueil VAURE'))
ecrire('templates/index.json',json.dumps({"layout":"vaure","sections":{"main":{"type":"vaure-home","settings":{}}},"order":["main"]},indent=2))

# fiches produit
cssp=None;cas=[]
for f in sorted(glob.glob(M+'/produit-*.html')):
    h=re.match(r'.*produit-([a-z]+)\.html',f).group(1)
    c,b=coupe(f)
    assert cssp in (None,c),'css différente : '+f
    cssp=c
    # pas de faux formulaire d'avis : on renvoie vers l'e-mail
    nom=re.search(r'<h1>(.*?)</h1>',b).group(1)
    b=re.sub(r'<details class="ecr" id="ecrire">.*?</details>',
      '<a class="btn" href="mailto:contact@studio-vaure.com?subject=Mon%20avis%20sur%20'+nom.replace(' ','%20').replace("'",'%27')+'">Donner mon avis</a>',b,flags=re.S)
    b=re.sub(r'<script>(?:(?!</script>).)*getElementById\(\'avf\'\)(?:(?!</script>).)*</script>','',b,flags=re.S)
    b=b.replace('Vous l\'avez reçue ? Donnez le vôtre.','Vous l\'avez reçue ? Écrivez-nous votre avis.')
    ecrire(f'snippets/vp-{h}.liquid',b)
    cas.append(f"{{%- when '{PH.get(h,h)}' -%}}{{%- render 'vp-{h}' -%}}")
ecrire('assets/vaure-pp.css',cssp)
ecrire('sections/vaure-product.liquid','{%- case product.handle -%}\n'+'\n'.join(cas)+
  "\n{%- else -%}<main style=\"padding:140px 24px;text-align:center\"><h1>{{ product.title }}</h1><p>{{ product.price | money }}</p><a href=\"/collections/all\">Voir la collection</a></main>\n{%- endcase -%}"+SCH('Fiche VAURE'))
ecrire('templates/product.json',json.dumps({"layout":"vaure","sections":{"main":{"type":"vaure-product","settings":{}}},"order":["main"]},indent=2))
for p in sorted(glob.glob(OUT+'/*/*')):
    if not p.endswith('.py'): print(os.path.relpath(p,OUT),os.path.getsize(p))

# collection
c,b=coupe(M+'/collection.html')
ecrire('assets/vaure-col.css',c)
ecrire('sections/vaure-collection.liquid',b+SCH('Collection VAURE'))
ecrire('templates/collection.json',json.dumps({"layout":"vaure","sections":{"main":{"type":"vaure-collection","settings":{}}},"order":["main"]},indent=2))
print('collection ok',len(c),len(b))

# pages (histoire, journal, article, faq, contact) : gabarit page.<nom>.json
for h in ['histoire','journal','article','faq','contact','charges','sol','essentiels','coffrets','composer','comparer']:
    c,b=coupe(M+f'/{h}.html')
    assert c==open(OUT+'/assets/vaure-col.css').read()
    ecrire(f'sections/vaure-page-{h}.liquid',b+SCH('Page VAURE '+h))
    ecrire(f'templates/page.{h}.json',json.dumps({"layout":"vaure","sections":{"main":{"type":f"vaure-page-{h}","settings":{}}},"order":["main"]},indent=2))
print('pages ok')
