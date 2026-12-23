set -e
# --- prix : une huile n'est pas au kilo
sed -i "s/  elsif sachet == false and v.unit_price_measurement/  elsif sachet == false and v.unit_price_measurement and p.type contains 'Huile' == false/" snippets/prix-kilo.liquid
sed -i "s/  if v.title contains 'au kilo'/  assign huile = false\n  if p.type contains 'Huile'\n    assign huile = true\n  endif\n  if v.title contains 'au kilo'/; s/ and p.type contains 'Huile' == false/ and huile == false/" snippets/prix-kilo.liquid
# --- recherche : prix vraiment achetable
sed -i 's/{{ r.price | money_without_currency }}[^<]*<\/b>/{% assign rv = r.selected_or_first_available_variant %}{% if r.variants.size > 1 %}dès {% endif %}{{ rv.price | money_without_currency }} €{% if rv.title contains "au kilo" %}\/kg{% endif %}<\/b>/' sections/recherche.liquid
# --- liens des rayons
sed -i "s/{{ routes.all_products_collection_url }}/{{ collections['jambons'].url }}/" sections/a-jambons.liquid
sed -i "s/{{ routes.all_products_collection_url }}/{{ collections['charcuterie'].url }}/" sections/a-charcuterie.liquid
# --- photos plus legeres
for f in histoire recolte chene a-charcuterie table fin bandeau
do
  sed -i -E "s/\{\{ '([a-z]+)\.jpg' \| asset_url \}\}\{% endif %\}\"/{{ '\1.jpg' | asset_img_url: '1400x' }}{% endif %}\"{% unless section.settings.image %} srcset=\"{{ '\1.jpg' | asset_img_url: '600x' }} 600w, {{ '\1.jpg' | asset_img_url: '900x' }} 900w, {{ '\1.jpg' | asset_img_url: '1400x' }} 1400w\" sizes=\"(max-width: 700px) 60vw, 50vw\"{% endunless %}/" sections/$f.liquid
done
sed -i 's/sizes="(max-width: 700px) 60vw, 50vw"/sizes="(max-width: 700px) 60vw, 100vw"/' sections/bandeau.liquid
sed -i -E "s/<img src=\"\{\{ 'tranches.jpg' \| asset_url \}\}\"/<img src=\"{{ 'tranches.jpg' | asset_img_url: '1400x' }}\" srcset=\"{{ 'tranches.jpg' | asset_img_url: '900x' }} 900w, {{ 'tranches.jpg' | asset_img_url: '1400x' }} 1400w\" sizes=\"(max-width: 700px) 60vw, 100vw\"/" sections/produit.liquid
sed -i 's/background:url(grain.png) 0 0\/640px/background-position:0 0;background-size:640px/' assets/style.css
# --- avis de l'accueil : rien tant qu'il n'y a pas de vrai avis
sed -i "s/^<section class=\"sec\"><h2>{{ section.settings.titre }}<\/h2>{% render 'avis' %}\(.*\)<\/section>$/{%- assign vrais = 0 -%}{%- for a in shop.metaobjects.avis_client.values -%}{%- unless a.exemple.value or a.prenom.value == blank -%}{%- assign vrais = vrais | plus: 1 -%}{%- endunless -%}{%- endfor -%}{% if vrais > 0 or request.design_mode %}<section class=\"sec\"><h2>{{ section.settings.titre }}<\/h2>{% render 'avis' %}\1<\/section>{% endif %}/" sections/avis-accueil.liquid
# --- fiche produit
sed -i 's/"jambon-campo,jabuguito,huile-coupage"/"jambon-campo,salchichon,huile-coupage,chorizo"/; s/"jambon-b100,chorizo,huile-coffret"/"jambon-b100,chorizo,huile-coffret,huile-coupage"/' sections/produit.liquid
sed -i "s/{% assign nn = '' %}{% for k in autres %}{% assign p = all_products\[k\] %}{% if p.id and p.id != product.id %}/{% assign nn = '' %}{% assign vus = 0 %}{% for k in autres %}{% assign p = all_products[k] %}{% if p.id and p.id != product.id and vus < 3 %}{% assign vus = vus | plus: 1 %}/" sections/produit.liquid
sed -i 's/Sur demande : écrivez-nous, on vous donne le poids et le prix exact\./Chaque pièce a son poids. <a href="\/pages\/contact?produit={{ product.title | append: ", " | append: v.title | url_encode }}"><b class="dem">Demander le prix<\/b><\/a>/' sections/produit.liquid
sed -i 's/href="\/pages\/contact">Demander le poids/href="\/pages\/contact?produit={{ product.title | url_encode }}">Demander le poids/' sections/produit.liquid
sed -i 's/<p class="erreur" role="alert" hidden><\/p>{% endform %}/<p class="erreur" role="alert" hidden><\/p>{% if product.available %}<p class="envoi">Livré en France : 5,90 € en point relais, 9,90 € à la maison. Offert dès {{ settings.offert_des }} €.<\/p>{% endif %}{% endform %}/' sections/produit.liquid
# --- panier vide
sed -i "s/<div class=\"choix\"><a class=\"lien\" href=\"{{ routes.all_products_collection_url }}\">Voir la boutique<\/a><\/div><\/section>{%- else -%}/<div class=\"choix\"><a class=\"lien\" href=\"{{ routes.all_products_collection_url }}\">Voir la boutique<\/a><\/div><h2 style=\"font-size:clamp(28px,3vw,38px);margin:64px 0 16px\">Pour commencer<\/h2>{% assign idees = 'jambon-cebo,chorizo,huile-coupage' | split: ',' %}{% for k in idees %}{% assign p = all_products[k] %}{% if p.id %}<div class=\"item\"><div><h3><a href=\"{{ p.url }}\">{{ p.metafields.jimenez.nom | default: p.title }}<\/a><\/h3><i><\/i><b>{% if p.variants.size > 1 %}dès {% endif %}{{ p.selected_or_first_available_variant.price | money_without_currency }} €<\/b><\/div><p>{{ p.metafields.jimenez.sous }}<\/p><\/div>{% endfor_if %}{% endfor %}<p class=\"note\">* cebo : engraissé aux céréales · pimentón : paprika espagnol<\/p><\/section>{%- else -%}/; s/{% endfor_if %}/{% endif %}/; s/<section class=\"sec\" style=\"min-height:60vh\"><h1>Votre panier/<section class=\"sec n\" style=\"min-height:60vh\"><h1>Votre panier/" sections/panier.liquid
# --- textes : le désossé ne s'achète pas en ligne
sed -i 's/Prenez-le entier ou désossé, et laissez chacun se servir\./Prenez-le entier, et laissez chacun se servir./' assets/site.js
sed -i 's/prenez-le désossé, ou en sachets\./prenez-le en sachets, déjà tranché./g' templates/index.json templates/page.faq.json
# --- contact prerempli, espaces insecables
cat > debut.js <<'EOF'
{
  // pas de « % » ni de « ? » seul en debut de ligne
  document.querySelectorAll("h1,h2,h3,h3 a").forEach(h => h.childNodes.forEach(n => { if (n.nodeType === 3) n.data = n.data.replace(/ ([%?!:])/g, "\u00a0$1"); }));
  // demande de prix : le message est deja commence
  const p = new URLSearchParams(location.search).get("produit"), m = document.querySelector('textarea[name="contact[body]"]');
  if (p && m && !m.value) m.value = "Bonjour, je voudrais le poids et le prix de : " + p.slice(0, 120) + ".";
}
EOF
cat assets/site.js >> debut.js
mv debut.js assets/site.js
sed -i 's/ ?"/\\u00a0?"/g; s/<h2>${p.nom}</<h2>${p.nom.replace(" %", "\\u00a0%")}</' assets/site.js
cat >> assets/style.css <<'EOF'

/* finitions */
h1,h2,h3{text-wrap:balance}
.intro+.lien,.intro+details{margin-top:22px;display:inline-block}
.envoi{font-size:17px;margin:16px 0 0;max-width:460px;text-wrap:balance}
.dem{white-space:nowrap;color:var(--brique)}.opt.epuise{opacity:1}.opt.epuise input{opacity:.35}
.ligne,.item{position:relative}.ligne h3 a:after,.item h3 a:after{content:"";position:absolute;inset:0}
EOF
# --- titre, description et image pour Google et les partages
cat > snippets/partage.liquid <<'EOF'
{%- liquid
  assign titre = page_title
  assign texte = page_description
  case request.page_type
    when 'index'
      assign titre = 'Los Jimenez | Jambon ibérique, charcuterie et huile d’olive d’Espagne'
      assign texte = 'Jambon ibérique, charcuterie et huile d’olive vierge extra, venus d’Espagne. Livré en France, offert dès 90 €.'
    when 'cart'
      assign texte = 'Votre panier Los Jimenez.'
    when 'collection'
      if collection.handle == 'all'
        assign titre = 'La boutique'
        assign texte = 'Tous nos produits : jambons et épaules ibériques, charcuterie et huiles d’olive d’Espagne. Livré en France, offert dès 90 €.'
      elsif collection.handle == 'jambons'
        assign titre = 'Jambon ibérique, bellota et cebo'
        assign texte = 'Jambons ibériques bellota, cebo de campo et cebo, entiers ou en sachets de 100 g déjà tranchés. Livrés en France.'
      elsif collection.handle == 'epaules'
        assign titre = 'Épaule ibérique, bellota et cebo'
        assign texte = 'Épaules ibériques entières ou tranchées : plus petites que le jambon, au goût plus intense. Livrées en France.'
      elsif collection.handle == 'charcuterie'
        assign titre = 'Charcuterie ibérique, chorizo et saucisson'
        assign texte = 'Chorizo, saucisson et autres charcuteries ibériques d’Espagne. Livrés en France.'
      elsif collection.handle == 'huiles'
        assign titre = 'Huile d’olive vierge extra d’Espagne'
        assign texte = 'Huiles d’olive vierge extra La Matilla : arbequina, coupage, bidon d’un litre et coffret. Livrées en France.'
      endif
    when 'page'
      case page.handle
        when 'livraison'
          assign texte = 'Livraison en France métropolitaine : 5,90 € en point relais, 9,90 € à la maison, offerte dès 90 € de commande.'
        when 'retours'
          assign texte = 'Un produit abîmé, une erreur, un changement d’avis : comment faire.'
        when 'faq'
          assign titre = 'Questions fréquentes'
          assign texte = 'Bellota, cebo, jambon ou épaule, conservation, livraison : les réponses aux questions qu’on se pose devant un jambon ibérique.'
        when 'avis'
          assign titre = 'Avis des clients'
          assign texte = 'Les avis des clients Los Jimenez.'
        when 'contact'
          assign texte = 'Une question sur un jambon, une commande ou un cadeau ? Écrivez à Los Jimenez.'
      endcase
  endcase
  assign texte = texte | strip_html | replace: '*', '' | strip_newlines | truncate: 158
-%}
<title>{{ titre }}{% unless titre contains 'Los Jimenez' %} | Los Jimenez{% endunless %}</title>
{% if texte != blank %}<meta name="description" content="{{ texte | escape }}"><meta property="og:description" content="{{ texte | escape }}">{% endif %}
<link rel="canonical" href="{{ canonical_url }}">
<meta property="og:title" content="{{ titre | escape }}"><meta property="og:site_name" content="Los Jimenez"><meta property="og:url" content="{{ canonical_url }}"><meta property="og:locale" content="fr_FR"><meta property="og:type" content="{% if request.page_type == 'product' %}product{% else %}website{% endif %}">
<meta property="og:image" content="https:{% if request.page_type == 'product' and page_image %}{{ page_image | image_url: width: 1200 }}{% else %}{{ 'etal.jpg' | asset_img_url: '1200x' }}{% endif %}"><meta name="twitter:card" content="summary_large_image">
<style>#grain{background-image:url({{ 'grain.png' | asset_img_url: '512x' }})}</style>
{% if request.page_type == 'index' %}<script type="application/ld+json">{"@context":"https://schema.org","@type":"Organization","name":"Los Jimenez","url":{{ shop.url | json }},"logo":"https:{{ 'icone.png' | asset_url }}"}</script>{% endif %}
EOF
sed -i '/^<title>/,/^<meta property="og:title"/d' layout/theme.liquid
sed -i "s/^<link rel=\"icon\"/{% render 'partage', page_title: page_title, page_description: page_description, page_image: page_image, canonical_url: canonical_url %}\n&/" layout/theme.liquid
cat >> assets/style.css <<'EOF'
.fiche .vis.large{display:block!important}
@media(max-width:700px){.fiche .vis.large{height:auto}.fiche .vis.large img{position:static;height:auto}}
EOF
sed -i 's/<button type="submit" form="achat-form" class="lien" id="acheter"{% unless product.available %} disabled{% endunless %}>Ajouter au panier<\/button>/{% if product.available %}<button type="submit" form="achat-form" class="lien" id="acheter">Ajouter au panier<\/button>{% else %}<a class="lien" href="\/pages\/contact?produit={{ product.title | url_encode }}">Demander le poids<\/a>{% endif %}/' sections/produit.liquid
sed -i 's/<div class="qte" role="group" aria-label="Quantité">/<div class="qte" role="group" aria-label="Quantité"{% unless product.available %} style="display:none"{% endunless %}>/' sections/produit.liquid
sed -i 's/<b id="prix">{{ v0.price | money_without_currency }}[^<{]*</<b id="prix">{{ v0.price | money_without_currency }} €{% if v0.title contains "au kilo" %}\/kg{% endif %}</' sections/produit.liquid
