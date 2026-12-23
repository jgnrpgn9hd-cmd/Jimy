import json
D=json.load(open('donnees.json'));fr=lambda x:f'{x:g}'.replace('.',',')
COL={'jambon':745350070617,'epaule':745350103385,'charcuterie':745350136153,'huile':745350168921}
TY={'jambon':'Jambon','epaule':'Épaule','charcuterie':'Charcuterie','huile':'Huile d’olive'}
CW={'lomito-bellota':(.45,.45),'lomito':(.45,.45),'morcon-lomo':(.7,.8),'morcon-chorizo':(.7,.8)}
CL={'huile-coupage':500,'huile-verte':500,'huile-bidon':1000,'huile-coffret':750}
out=[]
for p in D['PRODUITS']:
    V=[]
    def v(n,prix,g=None,ml=None,dispo=True,kg=None):
        x={"optionValues":[{"optionName":"Format","name":n}],"price":f'{prix:.2f}',"inventoryPolicy":"DENY","inventoryItem":{"tracked":not dispo,"countryCodeOfOrigin":"ES","requiresShipping":True}}
        if g:x["unitPriceMeasurement"]={"quantityUnit":"G","quantityValue":g,"referenceUnit":"KG","referenceValue":1};x["showUnitPrice"]=True
        if ml:x["unitPriceMeasurement"]={"quantityUnit":"ML","quantityValue":ml,"referenceUnit":"L","referenceValue":1};x["showUnitPrice"]=True
        if kg:x["inventoryItem"]["measurement"]={"weight":{"unit":"KILOGRAMS","value":kg}}
        V.append(x)
    for f in p['f']:
        if f['id'] in('couteau','machine'):v(f['n'],f['p'],g=100,kg=.12)
        elif f['id']=='os':
            a,b=D['PIECES'][p['id']][:2];nm='Entier' if p['cat']=='jambon' else 'Entière'
            while a<b:v(f'{nm}, avec l’os, {fr(a)} à {fr(a+.5)} kg',f['k']*a,g=a*1000,kg=a+.5);a+=.5
        elif f['id']=='desosse':v(('Désossé' if p['cat']=='jambon' else 'Désossée')+', au kilo',f['k'],dispo=False)
        elif 'k' in f:
            if p['id']=='jabuguito':v('À la pièce, au kilo',f['k'],dispo=False)
            else:
                a,b=CW.get(p['id'],(.5,.6));v('À la pièce, '+(f'environ {a*1000:.0f} g' if a==b else f'{a*1000:.0f} à {b*1000:.0f} g'),f['k']*a,g=round(a*1000),kg=b)
        else:v('Coffret de 3 bouteilles de 25 cl' if p['id']=='huile-coffret' else 'Bouteille de 50 cl' if p['id'] in('huile-coupage','huile-verte') else 'Bidon de 1 L' if p['id']=='huile-bidon' else 'La bouteille',f['p'],ml=CL.get(p['id']),kg=1.2)
    m=lambda k,val,t='single_line_text_field':{"namespace":"jimenez","key":k,"type":t,"value":val}
    photo='large' if p['img'] in('trio','verte','bidon') else p['fond']
    M=[m('nom',p['nom']),m('court',p['court']),m('sous',p['sous']),m('accroche',p['accroche']),m('photo',photo),m('fiche','\n'.join(f'{a} : {b}' for a,b in p['fiche'] if '[' not in b),'multi_line_text_field')]
    if p['notes']:M.append(m('notes',json.dumps(p['notes'],ensure_ascii=False),'list.single_line_text_field'))
    if p.get('titre'):M+= [m('titre',p['titre']),m('texte','\n'.join(p['texte']),'multi_line_text_field')]
    if p.get('servir'):M.append(m('servir',p['servir']))
    ext='webp' if 'objet' in p['fond'] else 'jpg';t=p['nom'].replace('*','').replace('\xa0',' ')
    out.append({"input":{"title":t,"handle":p['id'],"descriptionHtml":f"<p>{p['intro']}</p>","productType":TY[p['cat']],"vendor":"Los Jimenez","status":"ACTIVE","collections":[f"gid://shopify/Collection/{COL[p['cat']]}"],"files":[{"originalSource":f"https://suwhhw-i0.myshopify.com/cdn/shop/t/2/assets/{p['img']}.{ext}","alt":p.get('alt') or t,"contentType":"IMAGE"}],"productOptions":[{"name":"Format","position":1,"values":[{"name":x["optionValues"][0]["name"]} for x in V]}],"variants":V,"metafields":M}})
    print(p['id'],p['fond'],[(x["optionValues"][0]["name"],x["price"]) for x in V],[r for r in p['fiche'] if '[' in r[1]])
open('produits.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in out))
assert 'zquez' not in open('produits.jsonl').read()
