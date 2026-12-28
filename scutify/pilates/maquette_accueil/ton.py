# Ton VAURE : on vouvoie, et on parle du geste plutôt que de la boutique.
# Passe finale sur toutes les pages générées. Les textes d'abord, puis le passage du « vous » au « tu ».
import re, glob, html as _h

# 1. Phrases réécrites (texte final, avant le passage au « tu »)
PHRASES = [
 ('<span class="a9-l"><span>Le studio</span></span> <span class="a9-l"><span>de Pilates,</span></span> <span class="a9-l"><span><em>chez vous.</em></span></span>',
  '<span class="a9-l"><span>Le Pilates,</span></span> <span class="a9-l"><span>dans votre</span></span> <span class="a9-l"><span><em>salon.</em></span></span>'),
 ("Le matériel des cours de Pilates au sol, pour pratiquer à la maison, à l'heure qui vous va.",
  "Le matériel des cours au sol, pour travailler votre centre à la maison. Le matin, ou le soir quand tout est calme."),
 ("Le matériel des cours de Pilates au sol, pour pratiquer à la maison, à l&#39;heure qui vous va.",
  "Le matériel des cours au sol, pour travailler votre centre à la maison. Le matin, ou le soir quand tout est calme."),
 ('Déroulez le tapis.', 'Vous déroulez votre tapis.'),
 ('La séance commence.', 'Votre séance commence.'),
 ('qui résistent', 'qui tirent en douceur'),
 ('Onze accessoires vendus un par un, et deux kits. Le prix est écrit sur chaque carte.',
  'Chaque pièce fait travailler une partie du corps : le centre, les bras, les fessiers ou les jambes.'),
 ('Le tapis, le cercle, les 3 bandes et le petit ballon. Le prix est la somme des quatre.',
  'Le tapis, le cercle, les 3 bandes et le petit ballon : de quoi faire vos premières séances. Le prix est la somme des quatre.'),
 ("Les avis s'affichent ici, au fil des commandes. Chacun vient d'une cliente qui a reçu sa pièce.",
  "Ils arrivent ici au fil des commandes, écrits par des clientes qui pratiquent avec leur pièce."),
 ('Une vraie personne vous répond', "Quelqu'un de l'équipe vous répond"),
 ('Une vraie personne répond à vos questions', "Quelqu'un de l'équipe répond à vos questions"),
]

# 2. « Vous » sujet + verbe
SUJET = {
 'avez':'as','demandez':'demandes','commencez':'commences','passez':'passes','prenez':'prends','écrivez':'écris',
 'pouvez':'peux','payez':'paies','trouvez':'trouves','recevez':'reçois','verrez':'verras','aimerez':'aimeras',
 'repoussez':'repousses','ratez':'rates','reprenez':'reprends','ajoutez':'ajoutes','préférez':'préfères',
 'gonflez':'gonfles','voulez':'veux','connaissez':'connais','achetez':'achètes','faites':'fais','êtes':'es',
 'montez':'montes','descendez':'descends','tenez':'tiens','gardez':'gardes','choisissez':'choisis','serrez':'serres',
 'allez':'vas','recevrez':'recevras','pourrez':'pourras','serez':'seras','aurez':'auras','souhaitez':'souhaites',
 'cherchez':'cherches','commandez':'commandes','utilisez':'utilises','sentez':'sens','respirez':'respires',
 'revenez':'reviens','changez':'changes','retournez':'retournes','renvoyez':'renvoies','inscrivez':"inscris",
}
# 3. Impératifs
IMPER = {
 'Commencez':'Commence','Donnez':'Donne','Choisissez':'Choisis','remplissez':'remplis','Montez':'Monte',
 'redescendez':'redescends','Serrez':'Serre','relâchez':'relâche','Écrivez':'Écris','écrivez':'écris','Respirez':'Respire',
 'Ouvrez':'Ouvre','Tournez':'Tourne','Tenez':'Tiens','tendez':'tends','reposez':'repose','Descendez':'Descends',
 'remontez':'remonte','revenez':'reviens','Prenez':'Prends','prenez':'prends','Gardez':'Garde','refermez':'referme',
 'Renvoyez':'Renvoie','Envoyez':'Envoie','Essayez':'Essaie','Levez':'Lève','changez':'change','Déroulez':'Déroule',
 'Battez':'Bats','Roulez':'Roule','Arrondissez':'Arrondis','creusez':'creuse','Inspirez':'Inspire','expirez':'expire',
 'choisissez':'choisis','Apprenez':'Apprends','Cochez':'Coche','Notez':'Note','Dessinez':'Dessine','montez':'monte',
 'passez':'passe','commencez':'commence','Allez':'Va','Remplissez':'Remplis','Ajoutez':'Ajoute','Découvrez':'Découvre',
 'Contactez':'Contacte','Écrivez-nous':'Écris-nous','Suivez':'Suis','Retrouvez':'Retrouve','Glissez':'Glisse',
 'Posez':'Pose','Placez':'Place','Pliez':'Plie','Allongez':'Allonge','Étirez':'Étire','Poussez':'Pousse','Tirez':'Tire',
 'Ramenez':'Ramène','Pressez':'Presse','Expirez':'Expire','Relâchez':'Relâche','Reposez':'Repose','Revenez':'Reviens',
 'Changez':'Change','Répétez':'Répète','Alternez':'Alterne','Enroulez':'Enroule','Gonflez':'Gonfle','Rangez':'Range',
}
FEM = {'commande','messagerie','note','réponse','première','couleur','séance','pratique','place','question','version',
 'boîte','taille','date','livraison','facture','marque','routine','journée','semaine','pièce','colonne','nuque','tête',
 'main','jambe','poitrine','respiration','posture','connexion','ville'}

def _pos(m):
    cap, w = m.group(1), m.group(2)
    if w[0].lower() in 'aeiouyéèêàâîïôœh': d='ton'
    elif w.lower() in FEM: d='ta'
    else: d='ton'
    return (d.capitalize() if cap=='V' else d)+' '+w

def tutoie(t):
    for a,b in [("Connectez-vous","Connecte-toi"),("connectez-vous","connecte-toi"),("Asseyez-vous","Assieds-toi"),
                ("asseyez-vous","assieds-toi"),("Allongez-vous","Allonge-toi"),("allongez-vous","allonge-toi"),
                ("Installez-vous","Installe-toi"),("cherchez-vous","cherches-tu"),
                ("Vos avis sur","Les avis sur"),(">Vos avis<",">Les avis<"),(">Vos<",">Tes<"),
                ("si vous vous inscrivez","si tu t'inscris"),("vous vous inscrivez","tu t'inscris")]:
        t=t.replace(a,b)
    # vous + (ne / l' / en / y) + verbe
    t=re.sub(r"\b([Vv])ous (ne |n'|n’|l'|l’|en |y |le |la |les )?([a-zéèêàç]+(?:ez|es))\b",
             lambda m:(('T' if m.group(1)=='V' else 't')+'u '+(m.group(2) or '')+SUJET[m.group(3)]) if m.group(3) in SUJET else m.group(0), t)
    # impératifs seuls
    t=re.sub(r"(?<![\wÀ-ÿ'’])([A-ZÉa-zéèêàâîôûç]+ez(?:-nous)?)\b(?!-vous)",
             lambda m: IMPER.get(m.group(1),m.group(1)), t)
    # vous complément
    for a,b in [('chez vous','chez toi'),('à vous','à toi'),('devant vous','devant toi'),('derrière vous','derrière toi'),
                ('pour vous','pour toi'),('avec vous','avec toi'),('face à vous','face à toi'),('de vous','de toi'),
                ('Chez vous','Chez toi'),('Pour vous','Pour toi')]:
        t=t.replace(a,b)
    t=re.sub(r"\bvous ([aeiouyéèêh])", r"t'\1", t)
    t=re.sub(r"\bvous\b", "te", t)
    t=re.sub(r"\b([Vv])otre ([A-Za-zÀ-ÿ\-]+)", _pos, t)
    t=re.sub(r"\bVos\b","Tes",t); t=re.sub(r"\bvos\b","tes",t)
    return t

def _texte_seul(s, fn):
    # n'agit que hors <style>
    out=[]; i=0
    for m in re.finditer(r'(?is)<style[^>]*>.*?</style>', s):
        out.append(fn(s[i:m.start()])); out.append(m.group(0)); i=m.end()
    out.append(fn(s[i:])); return ''.join(out)

SAUF = {'verre.html','tapis.html','phrase.html','mentions.html','cgv.html','confidentialite.html'}
def passe():
    for f in glob.glob('*.html'):
        if f in SAUF: continue
        s=open(f).read(); o=s
        for a,b in PHRASES: s=s.replace(a,b)
        if s!=o: open(f,'w').write(s)

def reste():
    r={}
    for f in glob.glob('*.html'):
        if f in SAUF: continue
        s=re.sub(r'(?is)<style[^>]*>.*?</style>',' ',open(f).read())
        for m in re.findall(r".{0,50}\b(?:[Vv]ous|[Vv]otre|[Vv]os)\b.{0,40}",_h.unescape(s)): r.setdefault(m.strip(),f)
    return r

if __name__=='__main__':
    passe()
    for k,v in reste().items(): print(v,'|',k)
