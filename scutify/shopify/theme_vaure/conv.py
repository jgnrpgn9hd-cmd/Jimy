import re,sys,os
SRC='/home/user/Jimy/scutify/pilates/maquette_accueil/index.html'
OUT=os.path.dirname(os.path.abspath(__file__))
CDN='https://cdn.shopify.com/s/files/1/1111/4142/1393/files/'
s=open(SRC).read()
s=s.replace('../shopify/assets/',CDN)
# liens
PH={'barre':'barre-ondulee'}
def prod(m):
    h=m.group(1);return '/products/'+PH.get(h,h)
s=re.sub(r'produit-([a-z]+)\.html',prod,s)
MAP={'index.html':'/','collection.html':'/collections/all','panier.html':'/cart','commande.html':'/cart',
'compte.html':'/account','recherche.html':'/search','cgv.html':'/policies/terms-of-service',
'confidentialite.html':'/policies/privacy-policy','livraison.html':'/policies/shipping-policy',
'retours.html':'/policies/refund-policy','mentions.html':'/policies/legal-notice',
'contact.html':'/pages/contact','faq.html':'/pages/faq','histoire.html':'/pages/histoire','journal.html':'/pages/journal'}
for a,b in MAP.items():
    s=re.sub(r'(["\'])'+re.escape(a)+r'(#[^"\']*)?\1',lambda m:m.group(1)+b+(m.group(2) or '')+m.group(1),s)
# le bouton Commander du tiroir : passe par le vrai paiement
s=s.replace('<a class="btn" href="/cart">Commander</a>','<a class="btn" href="/checkout" data-vco>Commander</a>')
hb=s.find('<body');head=s[:hb]
css=[];
for m in re.finditer(r'<style[^>]*>(.*?)</style>',head,re.S): css.append(m.group(1))
css='\n'.join(css)
css=re.sub(r'/\*.*?\*/','',css,flags=re.S)
css=re.sub(r'\s*\n\s*','\n',css).strip()
body=s[hb:s.rfind('</body>')]
bodytag=re.match(r'<body([^>]*)>',body).group(1)
body=body[body.find('>')+1:]
fs=body.find('<script');mark=body[:fs];js=body[fs:]
assert '<style' not in mark
os.makedirs(OUT+'/assets',exist_ok=True);os.makedirs(OUT+'/layout',exist_ok=True);os.makedirs(OUT+'/templates',exist_ok=True)
open(OUT+'/assets/vaure.css','w').write(css)
icon=re.search(r'<link rel="icon"[^>]+>',head).group(0)
lay='''<!doctype html>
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
{{ 'vaure.css' | asset_url | stylesheet_tag }}
{{ content_for_header }}
</head>
<body'''+bodytag+'''>
{{ content_for_layout }}
</body>
</html>
'''
open(OUT+'/layout/vaure.liquid','w').write(lay)
# variantes Shopify pour le passage en caisse
V={'ballon-':'56335050965329','cercle-':'56335052243281','bandes-':'56335052276049','brique-':'56335052308817',
'tapis-Beige':'56335059812689','tapis-Blanc':'56335059845457','tapis-Bleu menthe':'56335059878225',
'kit-Beige':'56335162868049','kit-Gris-vert':'56335162900817','bracelets-Blanc':'56335059747153','bracelets-Thé au lait':'56335059779921',
'kitmarron-':'68336661922129','coffret-':'68336661954897',
'rouleau-Bleu':'68336661791057','rouleau-Noir':'68336661823825','rouleau-Taupe':'68336661856593'}
import json
shopjs='''<script id="vaureshop">(function(){
var V=%s;
function go(e){var a=e.target.closest('[data-vco]');if(!a)return;e.preventDefault();
var P=[];try{P=JSON.parse(localStorage.getItem('vaure_panier'))||[]}catch(x){}
var it=[],man=[];P.forEach(function(x){var id=V[x.k];if(id)it.push({id:+id,quantity:x.q});else man.push(x.n)});
if(man.length){alert('Bientôt disponible : '+man.join(', ')+'.');return}
if(!it.length){location.href='/collections/all';return}
fetch('/cart/clear.js',{method:'POST'}).then(function(){return fetch('/cart/add.js',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({items:it})})})
.then(function(r){if(!r.ok)throw 0;location.href='/checkout'}).catch(function(){alert('La commande n\\u2019est pas encore ouverte. Merci de réessayer bientôt.')})}
document.addEventListener('click',go)})();</script>
'''%json.dumps(V,ensure_ascii=False)
tpl=mark+js+shopjs+'\n{% schema %}\n{"name":"Accueil VAURE","tag":"div","class":"vaure-home"}\n{% endschema %}\n'
os.makedirs(OUT+'/sections',exist_ok=True)
# évite que Liquid interprète des {{ ou {% du contenu
assert '{{' not in mark+js and '{%' not in mark+js, 'liquid-like'
open(OUT+'/sections/vaure-home.liquid','w').write(tpl)
open(OUT+'/templates/index.json','w').write(json.dumps({"layout":"vaure","sections":{"main":{"type":"vaure-home","settings":{}}},"order":["main"]},indent=2))
for f in ['assets/vaure.css','layout/vaure.liquid','sections/vaure-home.liquid','templates/index.json']:
    print(f,os.path.getsize(OUT+'/'+f))
print(sorted(set(re.findall(r'href="([^"]*)"',mark)))[:60])
