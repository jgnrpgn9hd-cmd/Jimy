import re,json,os,shutil,html
S='../site/';T='theme/'
shutil.rmtree(T,ignore_errors=True)
for d in('assets','config','layout','locales','sections','snippets','templates'):os.makedirs(T+d)
def w(p,s):open(T+p,'w').write(s if isinstance(s,str) else json.dumps(s,ensure_ascii=False,indent=1))
rd=lambda f:open(S+f).read()
for f in os.listdir(S+'img'):shutil.copy(S+'img/'+f,T+'assets/'+f)
w('assets/polices.css',rd('polices.css'))
css=re.sub(r'url\(img/',r'url(',rd('style.css'))
css+='''
/* propre a Shopify */
.shopify-section-group-header-group{display:contents}
.opt.epuise{opacity:.6;cursor:default}.lien[disabled]{opacity:.55;cursor:default;transform:none}
.qte a,.qte button{display:grid;place-items:center;width:46px;height:46px;font:700 28px/1 Alegreya,serif}
.unite{display:block;font-weight:400;font-size:16px}.erreur{font-weight:700;margin-top:16px}
.pan .vignette{flex:0 0 92px!important;height:92px;background:#2A1812;border-radius:8px;overflow:hidden}.pan .vignette img{width:100%;height:100%;object-fit:cover;display:block}
.vis .suite{position:static}.rte>*:first-child{margin-top:0}
body.avec-achat .achat .lien{white-space:nowrap}
@media(max-width:700px){.pan>div.vignette{flex:0 0 76px!important;height:76px}.pan>div.vignette+div{flex:1 1 180px!important}}
'''
w('assets/style.css',css)
v=rd('volume.js').replace('document.querySelector("#vue:not([hidden]) .vis.objet") || document.querySelector("#home:not([hidden]) .entree>div:last-child")','document.querySelector(".vis.objet") || document.querySelector("#home .entree>div:last-child")')
assert '".vis.objet"' in v
w('assets/volume.js',v)
J=lambda o:json.dumps(o,ensure_ascii=False,indent=1)
def schema(name,settings,**k):
    d={"name":name,"settings":settings};d.update(k);return '\n{% schema %}\n'+J(d)+'\n{% endschema %}\n'
def txt(i,l,d,t='textarea'):return {"type":t,"id":i,"label":l,"default":d}
def pic(i='image',l='Photo'):return {"type":"image_picker","id":i,"label":l}
# --- accueil : chaque section devient modifiable
h=rd('index.html');h=h[h.index('<main id="home">'):h.index('<main id="vue"')]
URL={'#boutique':"{{ routes.all_products_collection_url }}",'#histoire':"{{ routes.root_url }}#histoire"}
def conv(sec,name):
    st=[];n={'t':0,'p':0,'b':0,'i':0}
    def img(m):
        n['i']+=1;k='image' if n['i']==1 else f"image{n['i']}";a=m.group(0);src=re.search(r'img/([^"]+)',a).group(1)
        if src.endswith('.svg'):n['i']-=1;return re.sub(r'src="img/[^"]+"',"src=\"{{ '"+src+"' | asset_url }}\"",a)
        st.append(pic(k));rest=re.sub(r'<img src="[^"]+" ?','',a)[:-1]
        return "<img src=\"{% if section.settings."+k+" %}{{ section.settings."+k+" | image_url: width: 1600 }}{% else %}{{ '"+src+"' | asset_url }}{% endif %}\" "+rest+('' if 'loading' in rest or 'lame' in src else ' loading="lazy"')+'>'
    def h2(m):n['t']+=1;k=f"titre{n['t']}";st.append(txt(k,'Titre',m.group(2).strip(),'text'));return m.group(1)+'{{ section.settings.'+k+' }}</h2>'
    def p(m):
        n['p']+=1;note='class="note"' in m.group(1);k='note' if note else f"texte{n['p']}";st.append(txt(k,'Traduction (en bas)' if note else 'Texte',m.group(2).strip().replace("'",'"') if '<em' in m.group(2) else m.group(2).strip()));return m.group(1)+'{{ section.settings.'+k+' }}</p>'
    def b(m):n['b']+=1;k=f"bouton{n['b']}";st.append(txt(k,'Bouton',m.group(3),'text'));return f'<a class="{m.group(1)}" href="{URL[m.group(2)]}">'+'{{ section.settings.'+k+' }}</a>'
    sec=re.sub(r'<img [^>]+>',img,sec);sec=re.sub(r'(<h2[^>]*>)(.*?)</h2>',h2,sec);sec=re.sub(r'(<p[^>]*>)(.*?)</p>',p,sec,flags=re.S);sec=re.sub(r'<a class="(lien[^"]*)" href="(#[a-z]+)">(.*?)</a>',b,sec)
    return sec,st
def bloc(i):
    a=h.index(f'<section id="{i}"');return h[a:h.index('</section>',a)+10]
LIGNE='''{% for p in section.settings.produits %}<div style="padding: 13px 0"><div style="display: flex; align-items: baseline; gap: 10px"><h3 style="font-size: 23px"><a href="{{ p.url }}">{{ p.metafields.jimenez.court | default: p.title }}</a></h3><span aria-hidden="true" style="flex: 1; min-width: 16px; border-bottom: 3px dotted; opacity: .6"></span><span style="font-size: 22px; font-weight: 700; white-space: nowrap">{% render 'prix-kilo', p: p, sachet: SACHET %}</span></div><p style="margin: 2px 0 0; font-size: 18px">{{ p.metafields.jimenez.sous }}</p></div>{% endfor %}'''
order=[]
def add(k,typ,settings=None,blocks=None):
    d={"type":typ}
    if settings:d["settings"]=settings
    if blocks:d["blocks"]={f"b{i}":x for i,x in enumerate(blocks)};d["block_order"]=list(d["blocks"])
    order.append((k,d))
# banniere
mots=re.findall(r'<span>(.*?)</span>',h[h.index('<div class="defile"'):h.index('</div></div></div>')])[:6]
w('sections/banniere.liquid','''{%- assign mots = section.settings.mots | newline_to_br | split: '<br />' -%}
<div class="defile" role="note" aria-label="{{ mots | join: ', ' | strip_newlines | escape }}"><div class="file" aria-hidden="true">{% for i in (1..3) %}<div>{% for m in mots %}<span>{{ m | strip }}</span>{% endfor %}</div>{% endfor %}</div></div>'''+schema('Bannière qui défile',[txt('mots','Une phrase par ligne','\n'.join(mots))],presets=[{"name":"Bannière qui défile"}]))
add('banniere','banniere')
a=h.index('<section class="entree"');hero=h[a:h.index('</section>',a)+10]
hero=re.sub(r'(<h1[^>]*>).*?</h1>',lambda m:m.group(1)+"{% assign mots = section.settings.titre | split: ' ' %}{% for m in mots %}<span class=\"mot\"><span style=\"animation-delay:{{ forloop.index0 | times: 0.12 | plus: 0.1 }}s\">{{ m }}</span></span> {% endfor %}</h1>",hero,flags=re.S)
hero,st=conv(hero,'Accueil');hero=hero.replace('alt="Tranche','fetchpriority="high" crossorigin="anonymous" alt="Tranche')
w('sections/hero.liquid',hero+schema('Haut de page',[txt('titre','Grand titre','Tout commence sous un arbre.','text')]+st));add('hero','hero')
for i,nm in(('histoire','Histoire : l’olivier'),('recolte','Histoire : la récolte')):
    s,st=conv(bloc(i),nm);w(f'sections/{i}.liquid',s+schema(nm,st));add(i,i)
# huiles
s=bloc('a-huiles');i=s.index('<div class="glisse"');gl=re.match(r'<div class="glisse"[^>]*>',s[i:]).group(0)
s2,st=conv(s[:i],'x');c1=re.search(r'<img src="img/arbequina[^>]*style="([^"]*)"',s).group(1);c3=re.search(r'<img src="img/trio[^>]*style="([^"]*)"',s).group(1);h3=re.search(r'<h3 style="([^"]*)"',s).group(1)
w('sections/huiles.liquid',s2+gl+'''{% for p in section.settings.produits %}<div style="display: flex; flex-direction: column"><div style="height: 380px; overflow: hidden"><img src="{{ p.featured_image | image_url: width: 900 }}" alt="{{ p.featured_image.alt | escape }}" loading="lazy" style="{% if p.metafields.jimenez.photo == 'large' %}'''+c3+'{% else %}'+c1+'''{% endif %}"></div><h3 style="'''+h3+'''"><a href="{{ p.url }}">{{ p.title }}</a></h3><p style="margin: 6px 0 0; font-size: 18px">{{ p.metafields.jimenez.sous }}</p><div style="font-size: 18px; font-weight: 700; margin: 8px 0 14px">{{ p.price | money_without_currency }} €</div>{% render 'ajout-rapide', p: p %}</div>{% endfor %}</div></section>'''+schema('Les huiles',st+[{"type":"product_list","id":"produits","label":"Produits","limit":6}]));add('huiles','huiles',{"produits":["huile-arbequina","huile-coupage","huile-coffret"]})
w('sections/carrelage.liquid','<div class="mur" aria-hidden="true"></div>'+schema('Bande de carrelage',[],presets=[{"name":"Bande de carrelage"}]));add('carrelage','carrelage')
s,st=conv(bloc('chene'),'x');w('sections/chene.liquid',s+schema('Histoire : le chêne',st));add('chene','chene')
a=h.index('<section class="bandeau"');s,st=conv(h[a:h.index('</section>',a)+10],'x');w('sections/bandeau.liquid',s+schema('Grande photo',st,presets=[{"name":"Grande photo"}]));add('bandeau','bandeau')
def lignes(i,nm,sachet,hs):
    s=bloc(i);k=s.index('<div style="padding: 13px 0">');m=list(re.finditer(r'<div style="padding: 13px 0">.*?</p></div>',s));e=m[-1].end()
    s=s[:k]+'@@L@@'+s[e:];s,st=conv(s,'x');s=s.replace('@@L@@',LIGNE.replace('SACHET',sachet))
    w(f'sections/{i}.liquid',s+schema(nm,st+[{"type":"product_list","id":"produits","label":"Produits","limit":8}]));add(i,i,{"produits":hs})
lignes('a-jambons','Les jambons','true',["jambon-jabugo","jambon-b100","jambon-campo"]);lignes('a-charcuterie','La charcuterie','false',["chorizo","salchichon"])
FIN=["jambon-cebo","jambon-b100","huile-coffret","jambon-jabugo","jambon-campo","epaule-b100"]
w('sections/jeu.liquid','''<section class="sec n brique"><div class="scene"><div class="jeu" id="jeu"></div><img src="{{ 'jambon-papier.svg' | asset_url }}" alt=""></div></section>
<script type="application/json" id="jeu-produits">{ '''+','.join("{% assign p = all_products['"+x+"'] %}\""+x+"\":{\"nom\":{{ p.metafields.jimenez.nom | default: p.title | json }},\"url\":{{ p.url | json }},\"note\":{{ p.metafields.jimenez.notes.value | json }} }" for x in FIN)+'}</script>'+schema('Jeu du jambon',[]));add('jeu','jeu')
s,st=conv(bloc('table'),'x');w('sections/table.liquid',s+schema('À table',st));add('table','table')
# FAQ
src=rd('pages.js');src=src[src.index('const FAQ = '):]
import subprocess
node='const LIVRAISON={offertDes:90,modes:{relais:{p:5.9},domicile:{p:9.9}}};'+rd('pages.js')+';'+rd('produits.js').replace('const LIVRAISON','const LIV2')+';console.log(JSON.stringify({FAQ,PAGES,PRODUITS,PIECES,N}))'
D=json.loads(subprocess.run(['node','-e',node],capture_output=True,text=True,check=True).stdout)
w('sections/faq.liquid','''<section class="sec {{ section.settings.fond }}{% if section.settings.note != blank %} n{% endif %}"><{{ section.settings.niveau }}>{{ section.settings.titre }}</{{ section.settings.niveau }}>{% if section.settings.intro != blank %}<p class="intro">{{ section.settings.intro }}</p>{% endif %}<div style="margin-top:28px">{% for block in section.blocks %}{% if block.type == 'theme' %}<h2 class="theme" {{ block.shopify_attributes }}>{{ block.settings.titre }}</h2>{% else %}<details class="q" {{ block.shopify_attributes }}><summary>{{ block.settings.question }}</summary><p>{{ block.settings.reponse }}</p></details>{% endif %}{% endfor %}</div>{% if section.settings.bouton != blank %}<div class="choix"><a class="lien gros" href="{{ section.settings.lien }}">{{ section.settings.bouton }}</a></div>{% endif %}{% if section.settings.note != blank %}<p class="note">{{ section.settings.note }}</p>{% endif %}</section>'''+schema('Questions',[txt('titre','Titre','FAQ','text'),{"type":"select","id":"niveau","label":"Niveau du titre","options":[{"value":"h1","label":"Titre de page"},{"value":"h2","label":"Titre de section"}],"default":"h2"},{"type":"select","id":"fond","label":"Fond","options":[{"value":"","label":"Papier"},{"value":"brique","label":"Brique"},{"value":"terre","label":"Terre"}],"default":""},{"type":"textarea","id":"intro","label":"Introduction"},{"type":"text","id":"bouton","label":"Bouton"},{"type":"url","id":"lien","label":"Lien du bouton"},{"type":"textarea","id":"note","label":"Traduction (en bas)"}],blocks=[{"type":"theme","name":"Thème","settings":[{"type":"text","id":"titre","label":"Titre"}]},{"type":"question","name":"Question","settings":[{"type":"text","id":"question","label":"Question"},{"type":"textarea","id":"reponse","label":"Réponse"}]}],presets=[{"name":"Questions"}]))
q=lambda x:{"type":"question","settings":{"question":x[0],"reponse":x[1]}}
# avis (contenu > metaobjets)
w('snippets/avis.liquid','''{%- liquid
  assign n = 0
  assign ex = false
  for a in shop.metaobjects.avis_client.values
    if produit == blank or a.produit.value.handle == produit.handle
      assign n = n | plus: 1
      if a.exemple.value or a.prenom.value == blank
        assign ex = true
      endif
    endif
  endfor
-%}
{% if n == 0 %}<p class="intro">Pas encore d’avis. Les premiers arriveront avec les premières commandes.</p>{% else %}{% if ex %}<p class="exemple">Exemples de mise en page. Les vrais avis des clients viendront ici.</p>{% endif %}<div class="lesavis">{% for a in shop.metaobjects.avis_client.values %}{% if produit == blank or a.produit.value.handle == produit.handle %}<article class="avis"><div class="notes" role="img" aria-label="{{ a.olives.value }} olives sur 5">{% for i in (1..5) %}<i class="{% if i <= a.olives.value %}on{% endif %}">{% render 'olive' %}</i>{% endfor %}</div><p>{{ a.texte.value | escape }}</p><footer><b>{% if a.exemple.value or a.prenom.value == blank %}[Prénom]{% else %}{{ a.prenom.value | escape }}{% endif %}</b>{% if produit == blank %}<a href="{{ a.produit.value.url }}">{{ a.produit.value.title }}</a>{% endif %}{% if a.exemple.value or a.prenom.value == blank %}<small>Exemple</small>{% endif %}</footer></article>{% endif %}{% endfor %}</div>{% endif %}''')
OL='<svg viewBox="0 0 60 48" aria-hidden="true"><g transform="translate(30 24) rotate(-24)"><ellipse rx="25" ry="18"/><circle cx="13" r="6"/></g></svg>'
w('snippets/olive.liquid',OL)
w('snippets/form-avis.liquid','''{% form 'contact', id: 'form-avis' %}{% if form.posted_successfully? %}<p class="ok" role="status">Merci ! On lit votre avis, et on le met en ligne après avoir vérifié la commande.</p>{% else %}{{ form.errors | default_errors }}<input type="hidden" name="contact[Sujet]" value="Avis client{% if produit %} : {{ produit.title | escape }}{% endif %}"><fieldset><legend>Combien d’olives ?</legend><div class="olives">{% for i in (1..5) %}<label><input type="radio" name="contact[Olives]" value="{{ i }}" required aria-label="{{ i }} sur 5">{% render 'olive' %}</label>{% endfor %}</div></fieldset>{% unless produit %}<label class="ch">Produit<select name="contact[Produit]">{% for p in collections.all.products limit: 50 %}<option>{{ p.title | escape }}</option>{% endfor %}</select></label>{% endunless %}<label class="ch">Prénom<input name="contact[Prénom]" required autocomplete="given-name"></label><label class="ch">E-mail<input type="email" name="contact[email]" required autocomplete="email"></label><label class="ch">Votre avis<textarea name="contact[Avis]" rows="4" required></textarea></label><label class="ch">Numéro de commande<input name="contact[Commande]" required></label><button class="lien gros" style="margin-top:16px">Envoyer mon avis</button>{% endif %}{% endform %}''')
w('sections/avis.liquid','''<section class="sec"><h1>{{ section.settings.titre }}</h1>{% render 'avis' %}</section><div class="mur" aria-hidden="true"></div><section class="sec"><h2>Vous avez goûté ?</h2><p class="intro">Un avis est publié seulement s’il vient d’une vraie commande. Bon ou mauvais, on le garde.</p>{% render 'form-avis' %}</section>'''+schema('Avis des clients',[txt('titre','Titre','Vos avis','text')]))
w('sections/avis-accueil.liquid','''<section class="sec"><h2>{{ section.settings.titre }}</h2>{% render 'avis' %}<a class="lien" href="{{ section.settings.lien }}">{{ section.settings.bouton }}</a></section>'''+schema('Avis (accueil)',[txt('titre','Titre','Ils ont goûté','text'),txt('bouton','Bouton','Donner mon avis','text'),{"type":"url","id":"lien","label":"Lien"}],presets=[{"name":"Avis (accueil)"}]))
add('avis','avis-accueil',{"lien":"/pages/avis"})
D["FAQ"]=json.loads(json.dumps(D["FAQ"],ensure_ascii=False).replace("On la pèse, on vous donne le prix exact, et vous payez seulement après avoir dit oui.","Vous choisissez une tranche de poids, et vous payez le prix du poids le plus bas de la tranche. Pour une pièce désossée, écrivez-nous : on vous donne le prix exact."))
ho=[x for t in D['FAQ'] for x in t[1] if len(x)>2]
add('faq','faq',{"titre":"On nous demande souvent","fond":"brique","bouton":"Toutes les questions","lien":"/pages/faq"},[q(x) for x in ho])
s,st=conv(bloc('fin'),'x');w('sections/fin.liquid',s+schema('Fin de page',st));add('fin','fin')
def tpl(items):return {"sections":dict(items),"order":[k for k,_ in items]}
w('templates/index.json',tpl(order))
notes=lambda l:'* '+' · '.join(l)
fb=[];[fb.extend([{"type":"theme","settings":{"titre":t}}]+[q(x) for x in l]) for t,l in D['FAQ']]
fb=json.loads(json.dumps(fb,ensure_ascii=False).replace('On la pèse, on vous donne le prix exact, et vous payez seulement après avoir dit oui.','Vous choisissez une tranche de poids, et vous payez le prix du poids le plus bas de la tranche. Pour une pièce désossée, écrivez-nous : on vous donne le prix exact.'))
def sec(typ,settings=None,blocks=None):
    d={"type":typ}
    if settings:d["settings"]=settings
    if blocks:d["blocks"]={f"b{i}":x for i,x in enumerate(blocks)};d["block_order"]=list(d["blocks"])
    return d
w('templates/page.faq.json',tpl([('carrelage',sec('carrelage')),('faq',sec('faq',{"titre":"FAQ","niveau":"h1","intro":"Toutes les questions qu’on se pose devant un jambon. Même celles qu’on n’ose pas poser au boucher.","note":notes([D['N'][k] for k in('bellota','campo','cebo')])},fb))]))
w('sections/ecrire.liquid','<section class="sec terre"><h2>{{ section.settings.titre }}</h2><p class="intro">{{ section.settings.texte }}</p><div class="choix"><a class="lien gros" href="/pages/contact">Nous écrire</a></div></section>'+schema('Nous écrire',[txt('titre','Titre','Pas trouvé votre réponse ?','text'),txt('texte','Texte','Écrivez-nous.')]))
w('templates/page.avis.json',tpl([('avis',sec('avis'))]))
w('sections/page.liquid','''<div class="mur" aria-hidden="true"></div><section class="sec"><div class="texte rte"><h1>{{ page.title }}</h1>{{ page.content }}</div><nav class="ancres" style="margin-top:48px" aria-label="Aide">{% for l in linklists['los-jimenez-aide'].links %}{% unless l.active %}<a href="{{ l.url }}">{{ l.title }}</a>{% endunless %}{% endfor %}</nav></section>'''+schema('Page',[]))
w('templates/page.json',tpl([('page',sec('page'))]))
w('sections/contact.liquid','''<div class="mur" aria-hidden="true"></div><section class="sec"><h1>Nous écrire</h1><p class="intro">{{ section.settings.intro }}</p>{% form 'contact' %}{% if form.posted_successfully? %}<p class="ok" role="status">Merci ! Votre message est parti. On vous répond vite.</p>{% else %}{{ form.errors | default_errors }}<label class="ch">Prénom<input name="contact[Prénom]" required autocomplete="given-name"></label><label class="ch">E-mail<input name="contact[email]" type="email" required autocomplete="email"></label><label class="ch">Votre message<textarea name="contact[body]" rows="6" required></textarea></label><button class="lien gros" style="margin-top:16px">Envoyer</button>{% endif %}{% endform %}</section>'''+schema('Contact',[txt('intro','Introduction','Une question sur un jambon, une commande, un cadeau ? Écrivez-nous.')]))
w('templates/page.contact.json',tpl([('contact',sec('contact'))]))
# prix
w('snippets/prix-kilo.liquid','''{%- liquid
  assign v = p.selected_or_first_available_variant
  if sachet
    for x in p.variants
      if x.title contains 'couteau'
        assign v = x
        break
      endif
    endfor
  else
    for x in p.variants
      if x.title contains 'avec l’os'
        assign v = x
        break
      endif
    endfor
  endif
  if v.title contains 'au kilo'
    echo v.price | money_without_currency
    echo ' €/kg'
  elsif sachet == false and v.unit_price_measurement
    echo v.unit_price | money_without_currency
    echo ' €/kg'
  else
    echo v.price | money_without_currency
    echo ' €'
  endif
-%}''')
w('snippets/ajout-rapide.liquid','''{% form 'product', p, class: 'ajout', style: 'margin:auto 0 0' %}<input type="hidden" name="id" value="{{ p.selected_or_first_available_variant.id }}"><button class="lien" aria-label="Ajouter au panier : {{ p.title | escape }}"{% unless p.available %} disabled{% endunless %}>{% if p.available %}Ajouter au panier{% else %}Bientôt de retour{% endif %}</button>{% endform %}''')
# boutique
w('snippets/rayon.liquid','''{%- assign l = c.products -%}
<section class="sec n{% if c.handle == 'charcuterie' %} terre{% endif %}" id="r-{{ c.handle }}"{% if c.handle == 'charcuterie' %} style="padding-bottom:170px"{% endif %}><{{ h }}>{{ c.title }}</{{ h }}><p class="intro" style="margin-bottom:32px">{{ c.description | strip_html }}</p>
{% if c.handle == 'huiles' %}<div class="cartes">{% for p in l %}<div class="carte"><a class="ph{% unless p.metafields.jimenez.photo == 'large' %} zoom{% endunless %}" href="{{ p.url }}" aria-label="{{ p.title | escape }}"><img src="{{ p.featured_image | image_url: width: 900 }}" alt="" loading="lazy"></a><h3><a href="{{ p.url }}">{{ p.title }}</a></h3><p>{{ p.metafields.jimenez.sous }}</p><b>{{ p.price | money_without_currency }} €</b>{% render 'ajout-rapide', p: p %}</div>{% endfor %}</div>
{% elsif c.handle == 'charcuterie' %}<div class="duo">{% for p in l %}<div class="item"><div><h3><a href="{{ p.url }}">{{ p.metafields.jimenez.nom | default: p.title }}</a></h3><i></i><b>{% render 'prix-kilo', p: p, sachet: false %}</b></div><p>{{ p.metafields.jimenez.sous }}</p></div>{% endfor %}</div>
{% else %}{% for p in l %}<div class="ligne"><div><h3><a href="{{ p.url }}">{{ p.metafields.jimenez.court | default: p.title }}</a></h3><p>{{ p.metafields.jimenez.sous }}</p></div><div class="prix">{% assign cles = "os|au kilo|machine|couteau" | split: "|" %}{% for k in cles %}{% assign t = nil %}{% for v in p.variants %}{% if v.title contains k %}{% assign t = v %}{% break %}{% endif %}{% endfor %}{% if t %}<div>{% case k %}{% when 'os' %}Avec l’os, au kilo<b>{{ t.unit_price | default: t.price | money_without_currency }} €</b>{% when 'au kilo' %}Sans os, au kilo<b>{{ t.price | money_without_currency }} €</b>{% when 'machine' %}100 g, machine<b>{{ t.price | money_without_currency }} €</b>{% else %}100 g, couteau<b>{{ t.price | money_without_currency }} €</b>{% endcase %}</div>{% else %}<div aria-hidden="true"></div>{% endif %}{% endfor %}</div>{% assign v = p.variants.first %}<div class="des-prix">{% if v.title contains '100 g' %}<b>{{ v.price | money_without_currency }} €</b>les 100 g{% else %}<b>{{ v.unit_price | default: v.price | money_without_currency }} €</b>{% if v.unit_price_measurement %}le kilo{% endif %}{% endif %}</div></div>{% endfor %}{% endif %}
{%- assign nn = '' -%}{%- for p in l -%}{%- for n in p.metafields.jimenez.notes.value -%}{%- unless nn contains n -%}{%- if nn != '' -%}{%- assign nn = nn | append: ' · ' -%}{%- endif -%}{%- assign nn = nn | append: n -%}{%- endunless -%}{%- endfor -%}{%- endfor -%}
{% if nn != '' %}<p class="note">* {{ nn }}</p>{% endif %}</section>''')
w('sections/boutique.liquid','''<div class="mur" aria-hidden="true"></div>{% assign cles = "jambons,epaules,charcuterie,huiles" | split: "," %}{% if collection.handle == 'all' or collection.handle == 'frontpage' %}<section class="sec" style="padding-bottom:16px"><h1>{{ section.settings.titre }}</h1><p class="intro">{{ section.settings.intro }}</p></section><nav class="ancres rayons" style="padding-left:var(--bord);padding-right:var(--bord)" aria-label="Rayons">{% for k in cles %}<a href="#r-{{ k }}">{{ collections[k].title }}</a>{% endfor %}</nav>{% for k in cles %}{% assign c = collections[k] %}{% render 'rayon', c: c, h: 'h2' %}{% endfor %}{% else %}<nav class="ancres rayons" style="padding-left:var(--bord);padding-right:var(--bord)" aria-label="Rayons"><a href="{{ routes.all_products_collection_url }}">Tout voir</a>{% for k in cles %}{% unless k == collection.handle %}<a href="{{ collections[k].url }}">{{ collections[k].title }}</a>{% endunless %}{% endfor %}</nav>{% paginate collection.products by 48 %}{% render 'rayon', c: collection, h: 'h1' %}{% if paginate.pages > 1 %}<div class="sec">{{ paginate | default_pagination }}</div>{% endif %}{% endpaginate %}{% endif %}'''+schema('Boutique',[txt('titre','Titre','Tout le comptoir','text'),txt('intro','Introduction','Cinq jambons, cinq épaules, dix charcuteries et trois huiles de La Matilla.')]))
w('templates/collection.json',tpl([('boutique',sec('boutique'))]))
w('templates/list-collections.json',tpl([('l',sec('rayons'))]))
w('sections/rayons.liquid','<section class="sec" style="min-height:60vh"><h1>La boutique</h1><div style="margin-top:28px">{% for c in collections %}{% if c.products_count > 0 %}<div class="item"><div><h3><a href="{{ c.url }}">{{ c.title }}</a></h3></div></div>{% endif %}{% endfor %}</div></section>'+schema('Rayons',[]))
# fiche produit
CONS={'jambon':["Comment le servir",["Sortez-le avant","Vingt minutes avant de manger. Froid, le jambon perd son goût."],["Étalez les tranches","Sur une assiette, sans les empiler. Le gras doit devenir brillant."],["Gardez-le simple","Du pain, un filet d’huile, et c’est tout. Avec les doigts, c’est encore mieux."]],'epaule':["Comment la servir",["Sortez-la avant","Vingt minutes avant de manger. Froide, l’épaule perd son goût."],["Coupez petit","Des tranches courtes et fines : l’épaule a plus de caractère que le jambon."],["Avec quoi ?","Du pain grillé, une tomate frottée, un filet d’huile."]],'huile':["Comment la goûter",["Sur du pain","Un bon pain, un filet d’huile, une pincée de sel. Rien d’autre."],["À la fin","Versez-la au dernier moment, sur le plat chaud. Le parfum monte tout de suite."],["À l’ombre","Gardez-la fermée, loin de la lumière et de la plaque de cuisson."]],'charcuterie':["Comment le servir",["À table","{{ m.servir }}"],["Sortez-le avant","Vingt minutes hors du froid. Le goût revient."],["Coupez au fur et à mesure","Tranchez seulement ce que vous mangez. Le reste sèche moins vite."]]}
TY={'jambon':'Jambon','epaule':'Épaule','charcuterie':'Charcuterie','huile':'Huile d’olive'};CO={'jambon':'jambons','epaule':'epaules','charcuterie':'charcuterie','huile':'huiles'}
pair={'jambon':["epaule-b100","chorizo","huile-arbequina"],'epaule':["jambon-b100","salchichon","huile-coupage"],'charcuterie':["jambon-campo","jabuguito","huile-coupage"],'huile':["jambon-b100","chorizo","huile-coffret"]}
serv='{% case product.type %}'+''.join('{% when "'+TY[k]+'" %}<h2>'+c[0]+'</h2><div class="infos">'+''.join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a,b in c[1:])+'</div>' for k,c in CONS.items())+'{% endcase %}'
pp='{% case product.type %}'+''.join('{% when "'+TY[k]+'" %}{% assign autres = "'+','.join(v)+'" | split: "," %}{% assign rk = "'+CO[k]+'" %}' for k,v in pair.items())+'{% else %}{% assign rk = "all" %}{% endcase %}'
w('sections/produit.liquid','''{%- assign m = product.metafields.jimenez -%}{%- assign v0 = product.selected_or_first_available_variant -%}'''+pp+'''
<div class="achat"><b id="prix">{{ v0.price | money_without_currency }} €</b><button type="submit" form="achat-form" class="lien" id="acheter"{% unless product.available %} disabled{% endunless %}>Ajouter au panier</button></div>
<section class="fiche"><div class="vis {{ m.photo }}">{% if product.featured_image %}<img src="{{ product.featured_image | image_url: width: 1400 }}" crossorigin="anonymous" fetchpriority="high" alt="{{ product.featured_image.alt | default: product.title | escape }}">{% endif %}{% if m.photo.value contains 'objet' %}<span class="aide" aria-hidden="true">Faites-le bouger</span>{% endif %}</div>
<div class="txt"><p class="fil"><a href="{{ routes.all_products_collection_url }}">Boutique</a>{% if collections[rk].title != blank %} / <a href="{{ collections[rk].url }}">{{ collections[rk].title }}</a>{% endif %}</p><h1>{{ m.nom | default: product.title }}</h1>{% if m.accroche != blank %}<p class="accroche">{{ m.accroche }}</p>{% endif %}<div class="rte" style="font-size:22px;margin:18px 0 0">{{ product.description }}</div>
{% form 'product', product, id: 'achat-form', class: 'ajout', style: 'margin:0' %}<fieldset><legend>{% if product.variants.size == 1 %}Le format{% else %}Choisir le format{% endif %}</legend>{% for v in product.variants %}{% if v.title contains 'au kilo' %}{% assign kilo = true %}{% else %}{% assign kilo = false %}{% endif %}<label class="opt{% unless v.available %} epuise{% endunless %}"><input type="radio" name="id" value="{{ v.id }}" data-prix="{{ v.price }}"{% if v.id == v0.id and v.available %} checked{% endif %}{% unless v.available %} disabled{% endunless %}><span><b>{% if v.title == 'Default Title' %}{{ product.title }}{% else %}{{ v.title }}{% endif %}</b><small>{% if kilo %}Sur demande : écrivez-nous, on vous donne le poids et le prix exact.{% elsif v.available == false %}Bientôt de retour.{% elsif v.unit_price_measurement %}soit {{ v.unit_price | money_without_currency }} €/{% if v.unit_price_measurement.reference_value != 1 %}{{ v.unit_price_measurement.reference_value }} {% endif %}{{ v.unit_price_measurement.reference_unit | replace: 'l', 'L' }}{% endif %}</small></span><b>{{ v.price | money_without_currency }} €{% if kilo %}/kg{% endif %}</b></label>{% endfor %}</fieldset>
<div style="display:flex;flex-wrap:wrap;align-items:center;gap:4px 32px;margin-top:18px"><div class="qte" role="group" aria-label="Quantité"><button type="button" data-n="-1" aria-label="Un de moins">−</button><span id="n">1</span><button type="button" data-n="1" aria-label="Un de plus">+</button></div><input type="hidden" name="quantity" value="1">{% if product.available %}<button class="lien gros">Ajouter au panier</button>{% else %}<a class="lien gros" href="/pages/contact">Demander le poids</a>{% endif %}</div><p class="erreur" role="alert" hidden></p>{% endform %}{% if m.notes.value != blank %}<p class="note">* {{ m.notes.value | join: ' · ' }}</p>{% endif %}</div></section>
<div class="mur" aria-hidden="true"></div>
<section class="sec">'''+serv+'''</section>
{% if product.type == 'Jambon' %}<section class="bandeau"><div><img src="{{ 'tranches.jpg' | asset_url }}" loading="lazy" alt="Tranches de jambon ibérique, brillantes, vues de très près"></div></section>{% endif %}
{% if m.titre != blank %}<section class="sec n brique"><h2>{{ m.titre }}</h2>{% assign tx = m.texte.value | newline_to_br | split: '<br />' %}{% for t in tx %}<p class="intro">{{ t | strip }}</p>{% endfor %}{% if m.texte.value contains '*' %}<p class="note">* bellota : gland</p>{% endif %}</section>{% endif %}
{% if m.fiche != blank %}<section class="sec"><h2>La fiche</h2><dl>{% assign fl = m.fiche.value | newline_to_br | split: '<br />' %}{% for l in fl %}{% assign kv = l | strip | split: ' : ' %}<div><dt>{{ kv[0] }}</dt><dd>{{ kv[1] }}</dd></div>{% endfor %}</dl></section>{% endif %}
<section class="sec terre"><h2>Les avis</h2>{% render 'avis', produit: product %}<details><summary class="lien">Donner mon avis</summary>{% render 'form-avis', produit: product %}</details></section>
{% if autres %}<section class="sec n"><h2 style="margin-bottom:24px">À poser à côté</h2>{% assign nn = '' %}{% for k in autres %}{% assign p = all_products[k] %}{% if p.id and p.id != product.id %}<div class="item"><div><h3><a href="{{ p.url }}">{{ p.metafields.jimenez.nom | default: p.title }}</a></h3><i></i><b>{% render 'prix-kilo', p: p, sachet: false %}</b></div><p>{{ p.metafields.jimenez.sous }}</p></div>{% for n in p.metafields.jimenez.notes.value %}{% unless nn contains n %}{% if nn != '' %}{% assign nn = nn | append: ' · ' %}{% endif %}{% assign nn = nn | append: n %}{% endunless %}{% endfor %}{% endif %}{% endfor %}{% if nn != '' %}<p class="note">* {{ nn }}</p>{% endif %}</section>{% endif %}
<script type="application/ld+json">{{ product | structured_data }}</script>'''+schema('Fiche produit',[]))
w('templates/product.json',tpl([('produit',sec('produit'))]))
# panier
w('sections/panier.liquid','''{%- if cart.item_count == 0 -%}<section class="sec" style="min-height:60vh"><h1>Votre panier</h1><p class="intro">Il est vide. Un bon jambon arrangerait ça.</p><div class="choix"><a class="lien" href="{{ routes.all_products_collection_url }}">Voir la boutique</a></div></section>{%- else -%}
<section class="sec n"><h1 style="margin-bottom:36px">Votre panier</h1><form action="{{ routes.cart_url }}" method="post" style="max-width:none;margin:0">{% for i in cart.items %}{% assign moins = i.quantity | minus: 1 %}{% assign plus = i.quantity | plus: 1 %}<div class="pan"><div class="vignette">{% if i.image %}<img src="{{ i.image | image_url: width: 240 }}" alt="">{% endif %}</div><div><h3><a href="{{ i.url }}">{{ i.product.metafields.jimenez.nom | default: i.product.title }}</a></h3><p>{% unless i.product.has_only_default_variant %}{{ i.variant.title }}, {% endunless %}{{ i.final_price | money_without_currency }} €</p></div><div class="qte"><a href="{{ routes.cart_change_url }}?line={{ forloop.index }}&quantity={{ moins }}" aria-label="Un de moins">−</a><span>{{ i.quantity }}</span><a href="{{ routes.cart_change_url }}?line={{ forloop.index }}&quantity={{ plus }}" aria-label="Un de plus">+</a></div><a class="lien nu" style="font-size:18px" href="{{ i.url_to_remove }}">Retirer</a><b>{{ i.final_line_price | money_without_currency }} €</b></div>{% endfor %}
{% assign seuil = settings.offert_des | times: 100 %}{% assign reste = seuil | minus: cart.total_price %}{% assign pc = cart.total_price | times: 100 | divided_by: seuil | at_most: 100 %}
<div class="tot"><div><span>Sous-total</span><b>{{ cart.total_price | money_without_currency }} €</b></div><p class="accroche" style="margin:20px 0 0">{% if reste <= 0 %}La livraison est offerte.{% else %}Plus que {{ reste | money_without_currency }} € et la livraison est offerte.{% endif %}</p><span class="jauge" aria-hidden="true"><i style="width:{{ pc }}%"></i></span><p>{{ settings.phrase_livraison }}</p><button type="submit" name="checkout" class="lien gros" id="payer">Passer commande</button><p><a href="{{ routes.all_products_collection_url }}">Continuer mes achats</a></p></div></form>
{%- assign nn = '' -%}{%- for i in cart.items -%}{%- for n in i.product.metafields.jimenez.notes.value -%}{%- unless nn contains n -%}{%- if nn != '' -%}{%- assign nn = nn | append: ' · ' -%}{%- endif -%}{%- assign nn = nn | append: n -%}{%- endunless -%}{%- endfor -%}{%- endfor -%}{% if nn != '' %}<p class="note">* {{ nn }}</p>{% endif %}</section>{%- endif -%}'''+schema('Panier',[]))
w('templates/cart.json',tpl([('panier',sec('panier'))]))
# recherche, 404, blog, article
w('sections/recherche.liquid','''<section class="sec" style="min-height:60vh"><h1>Rechercher</h1><form action="{{ routes.search_url }}" role="search"><label class="ch">Vous cherchez quoi ?<input type="search" name="q" value="{{ search.terms | escape }}"></label><button class="lien" style="margin-top:16px">Rechercher</button></form>{% if search.performed %}<div style="margin-top:36px">{% if search.results_count == 0 %}<p class="intro">Rien trouvé. Essayez « jambon » ou « huile ».</p>{% endif %}{% paginate search.results by 30 %}{% for r in search.results %}<div class="item"><div><h3><a href="{{ r.url }}">{{ r.title }}</a></h3>{% if r.object_type == 'product' %}<i></i><b>{{ r.price | money_without_currency }} €</b>{% endif %}</div></div>{% endfor %}{{ paginate | default_pagination }}{% endpaginate %}</div>{% endif %}</section>'''+schema('Recherche',[]))
w('templates/search.json',tpl([('r',sec('recherche'))]))
w('sections/introuvable.liquid','<section class="sec" style="min-height:60vh"><h1>Cette page a été mangée.</h1><p class="intro">Il ne reste que l’os. Repartez par la boutique.</p><div class="choix"><a class="lien gros" href="{{ routes.all_products_collection_url }}">Voir la boutique</a></div></section>'+schema('Page introuvable',[]))
w('templates/404.json',tpl([('p',sec('introuvable'))]))
w('sections/journal.liquid','<section class="sec" style="min-height:60vh"><h1>{{ blog.title }}</h1>{% for a in blog.articles %}<div class="item"><div><h3><a href="{{ a.url }}">{{ a.title }}</a></h3></div></div>{% endfor %}</section>'+schema('Journal',[]));w('templates/blog.json',tpl([('b',sec('journal'))]))
w('sections/article.liquid','<section class="sec"><div class="texte rte"><h1>{{ article.title }}</h1>{{ article.content }}</div></section>'+schema('Article',[]));w('templates/article.json',tpl([('a',sec('article'))]))
w('templates/gift_card.liquid','''{% layout none %}<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Carte cadeau</title>{{ 'polices.css' | asset_url | stylesheet_tag }}{{ 'style.css' | asset_url | stylesheet_tag }}</head><body><section class="sec"><h1>Carte cadeau</h1><p class="intro">{{ gift_card.balance | money_without_currency }} €</p><h2>{{ gift_card.code | format_code }}</h2></section></body></html>''')
w('sections/porte.liquid','''<section class="sec terre" style="min-height:100svh;display:grid;place-content:center;text-align:center"><img src="{{ 'logo-clair.svg' | asset_url }}" alt="Los Jimenez" style="width:min(420px,80vw);margin:auto"><p class="accroche" style="color:inherit;margin-top:28px">On ouvre bientôt.</p>{% form 'storefront_password' %}{{ form.errors | default_errors }}<label class="ch">Mot de passe<input type="password" name="password"></label><button class="lien" style="margin-top:16px">Entrer</button>{% endform %}</section>'''+schema('Boutique fermée',[]));w('templates/password.json',{"layout":"password",**tpl([('p',sec('porte'))])})
# en-tete, pied
L="linklists['los-jimenez']"
w('sections/en-tete.liquid','''<header class="tete"><a href="{{ routes.root_url }}" style="padding:0"><img src="{{ 'logo.svg' | asset_url }}" width="834" height="128" style="height:auto" alt="Los Jimenez"></a><button type="button" id="ouvre" aria-expanded="false" aria-controls="menu">Menu</button><nav id="menu" aria-label="Menu">{% assign lg = linklists[section.settings.menu].links %}{% for l in lg %}<a class="large" href="{{ l.url }}"{% if l.current %} aria-current="page"{% endif %}>{{ l.title }}</a>{% endfor %}<details class="tel" id="rayons" open><summary>La boutique</summary><div>{% assign cles = "jambons,epaules,charcuterie,huiles" | split: "," %}{% for k in cles %}<a href="{{ collections[k].url }}">{{ collections[k].title }}</a>{% endfor %}<a href="{{ routes.all_products_collection_url }}">Tout voir</a></div></details>{% for l in lg %}{% unless l.url contains '/collections/' %}<a class="tel" href="{{ l.url }}">{{ l.title }}</a>{% endunless %}{% endfor %}<details class="tel"><summary>Aide</summary><div>{% for l in linklists[section.settings.aide].links %}<a href="{{ l.url }}">{{ l.title }}</a>{% endfor %}</div></details></nav><a class="p" href="{{ routes.cart_url }}">Panier (<span id="compte">{{ cart.item_count }}</span>)</a></header><div id="voile" aria-hidden="true"></div>'''+schema('En-tête',[{"type":"link_list","id":"menu","label":"Menu","default":"main-menu"},{"type":"link_list","id":"aide","label":"Menu d’aide","default":"footer"}]))
w('sections/header-group.json',{"type":"header","name":"En-tête",**tpl([('tete',sec('en-tete',{"menu":"los-jimenez","aide":"los-jimenez-aide"}))])})
w('sections/pied.liquid','<footer class="pied"><div class="mur" aria-hidden="true"></div><div class="haut"><div class="ecrire"><p class="gros">{{ section.settings.titre }}</p><a class="lien" href="{{ section.settings.lien | default: \'/pages/contact\' }}">{{ section.settings.bouton }}</a></div><nav aria-label="Pied de page"><div><b>La boutique</b>{% for l in linklists[section.settings.boutique].links %}<a href="{{ l.url }}">{{ l.title }}</a>{% endfor %}</div><div><b>La maison</b>{% for l in linklists[section.settings.maison].links %}<a href="{{ l.url }}">{{ l.title }}</a>{% endfor %}</div><div><b>Aide</b>{% for l in linklists[section.settings.aide].links %}<a href="{{ l.url }}">{{ l.title }}</a>{% endfor %}</div></nav></div><img src="{{ \'logo-clair.svg\' | asset_url }}" width="1196" height="171" alt="Los Jimenez" loading="lazy"><div class="bas"><span>© {{ \'now\' | date: \'%Y\' }} Los Jimenez</span>{% for l in linklists[section.settings.legal].links %}<a href="{{ l.url }}">{{ l.title }}</a>{% endfor %}{% for p in shop.policies %}<a href="{{ p.url }}">{{ p.title }}</a>{% endfor %}</div></footer>'+schema('Pied de page',[txt('titre','Titre','Une question sur un jambon ?','text'),txt('bouton','Bouton','Nous écrire','text'),{"type":"url","id":"lien","label":"Lien du bouton"}]+[{"type":"link_list","id":i,"label":l} for i,l in (('boutique','Colonne La boutique'),('maison','Colonne La maison'),('aide','Colonne Aide'),('legal','Liens légaux (en bas)'))]))
w('sections/footer-group.json',{"type":"footer","name":"Pied de page",**tpl([('pied',sec('pied',{"boutique":"los-jimenez-boutique","maison":"los-jimenez-maison","aide":"los-jimenez-aide"}))])})
HEAD='''<!doctype html>
<html lang="{{ request.locale.iso_code }}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#F2E6CF">
<title>{{ page_title }}{% unless page_title contains 'Los Jimenez' %} | Los Jimenez{% endunless %}</title>
{% if page_description %}<meta name="description" content="{{ page_description | escape }}">{% endif %}
<link rel="canonical" href="{{ canonical_url }}">
<meta property="og:title" content="{{ page_title | escape }}"><meta property="og:site_name" content="Los Jimenez"><meta property="og:url" content="{{ canonical_url }}">{% if page_image %}<meta property="og:image" content="https:{{ page_image | image_url: width: 1200 }}">{% endif %}
<link rel="icon" type="image/png" href="{{ 'icone.png' | asset_url }}">
{{ 'polices.css' | asset_url | stylesheet_tag }}
{{ 'style.css' | asset_url | stylesheet_tag }}
{{ content_for_header }}
</head>
'''
w('layout/theme.liquid',HEAD+'''<body class="{% if request.page_type == 'product' %}avec-achat{% endif %}">
<div id="grain" aria-hidden="true"></div>
{% sections 'header-group' %}
<main id="{% if request.page_type == 'index' %}home{% else %}vue{% endif %}">
{{ content_for_layout }}
</main>
{% sections 'footer-group' %}
<div id="mot" role="status" hidden><span></span><a class="lien" href="{{ routes.cart_url }}">Voir le panier</a></div>
<script>window.LJ={ajout:{{ routes.cart_add_url | json }},panier:{{ routes.cart_url | json }},monnaie:"@ €"}</script>
<script src="{{ 'volume.js' | asset_url }}"></script>
<script src="{{ 'site.js' | asset_url }}"></script>
</body>
</html>''')
w('layout/password.liquid',HEAD+'<body>{{ content_for_layout }}</body></html>')
shutil.copy('../ch/logos/icone-brique.png','/tmp/ic.png') if 0 else None
from PIL import Image
Image.open('../ch/logos/icone-brique.png').resize((192,192),Image.LANCZOS).save(T+'assets/icone.png')
w('config/settings_schema.json',[{"name":"theme_info","theme_name":"Los Jimenez","theme_version":"1.0.0","theme_author":"Los Jimenez","theme_documentation_url":"https://help.shopify.com","theme_support_url":"https://help.shopify.com"},{"name":"Livraison","settings":[{"type":"number","id":"offert_des","label":"Livraison offerte dès (€)","default":90},{"type":"textarea","id":"phrase_livraison","label":"Phrase dans le panier","default":"5,90 € en point relais, 9,90 € à la maison. Vous choisissez à l’étape suivante."}]}])
w('config/settings_data.json',{"current":{"offert_des":90}})
w('locales/fr.default.json',{"general":{"nom":"Los Jimenez"}})
# JS
a=rd('app.js')
def cut(x,y):i=a.index(x);return a[i:a.index(y,i)]
anim=cut('const calme =','// ---------- avis').replace('if (!home.hidden) depart();','if (home) depart();')
jeu=cut('const JEU =','// ---------- animations')
jeu=jeu.replace('const p = P(FIN[rep[0]][rep[1]]);','const p = JP[FIN[rep[0]][rep[1]]];').replace('href="#${p.id}"','href="${p.url}"').replace('${note(p.notes)}','${p.note?.length ? `<p class="note">* ${p.note.join(" · ")}</p>` : ""}')
assert 'JP[' in jeu and 'p.url' in jeu
js='''{
const $ = s => document.querySelector(s), home = $("#home"), vue = $("#vue");
const esc = s => String(s).replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);
const eur = c => LJ.monnaie.replace("@", (c / 100).toFixed(2).replace(".", ","));
let JP = {}; try { JP = JSON.parse($("#jeu-produits").textContent); } catch {}
'''+jeu+anim+'''
// ---------- panier ----------
let minuteur, qte = 1;
document.addEventListener("submit", async e => {
  const f = e.target; if (!f.classList.contains("ajout")) return;
  e.preventDefault(); const er = f.querySelector(".erreur"); if (er) er.hidden = true;
  try {
    const r = await fetch(LJ.ajout + ".js", { method: "POST", headers: { Accept: "application/json" }, body: new FormData(f) }), d = await r.json();
    if (!r.ok) { if (er) { er.textContent = d.description || "Ce produit n’est plus disponible."; er.hidden = false; } return; }
    const c = await (await fetch(LJ.panier + ".js", { headers: { Accept: "application/json" } })).json();
    $("#compte").textContent = c.item_count; goutte();
    $("#mot span").textContent = d.product_title + " : ajouté au panier."; $("#mot").hidden = false; clearTimeout(minuteur); minuteur = setTimeout(() => $("#mot").hidden = true, 5000);
  } catch { f.submit(); }
});
const prix = () => { const r = $(".fiche input[name=id]:checked"), p = $("#prix"); if (r && p) p.textContent = eur(r.dataset.prix * qte); };
document.addEventListener("change", e => { if (e.target.closest(".fiche") && e.target.name === "id") prix(); if (e.target.name === "contact[Olives]") e.target.closest(".olives").querySelectorAll("label").forEach((l, i) => l.classList.toggle("on", i < +e.target.value)); });
// ---------- menu ----------
function menu(o) { $(".tete").classList.toggle("ouvert", o); $("#ouvre").setAttribute("aria-expanded", o); $("#ouvre").textContent = o ? "Fermer" : "Menu"; document.body.style.overflow = o ? "hidden" : ""; }
addEventListener("keydown", e => { if (e.key === "Escape" && $(".tete").classList.contains("ouvert")) { menu(false); $("#ouvre").focus(); } });
$("#voile").addEventListener("click", () => menu(false));
matchMedia("(min-width:701px)").addEventListener("change", () => menu(false));
document.addEventListener("click", e => {
  if (e.target.closest(".tete nav a")) menu(false);
  const b = e.target.closest("button"); if (!b) return;
  if (b.id === "ouvre") menu(!$(".tete").classList.contains("ouvert"));
  if (b.dataset.n) { qte = Math.max(1, qte + +b.dataset.n); $("#n").textContent = qte; b.closest("form").elements.quantity.value = qte; prix(); }
  if (b.dataset.r) { b.dataset.r === "x" ? rep = [] : rep.push(+b.dataset.r); jeu(); $("#jeu").classList.remove("joue"); void $("#jeu").offsetWidth; $("#jeu").classList.add("joue"); $("#jeu").querySelector("button,a").focus({ preventScroll: true }); }
});
jeu(); prix(); animer(home || vue); enVolume(); enCarreaux(home || vue);
}
'''
w('assets/site.js',js)
json.dump(D,open('donnees.json','w'),ensure_ascii=False)
