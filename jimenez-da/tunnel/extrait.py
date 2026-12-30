# Recopie ici les fichiers du tunnel envoyes au theme (dernier script theme_bash qui les contient).
import json,re,os,sys
T='/root/.claude/projects/-home-user-Jimy/671e7f6e-aa7c-57b7-a642-3a726a601dfd.jsonl';d=None
def ch(o):
    global d
    if isinstance(o,dict):
        if 'theme_bash' in str(o.get('name','')) and "cat > assets/table.js" in str(o.get('input',{}).get('script','')): d=o['input']['script']
        for v in o.values(): ch(v)
    elif isinstance(o,list):
        for v in o: ch(v)
for l in open(T):
    if 'assets/table.js' in l: ch(json.loads(l))
for f,c in re.findall(r"cat > (\S+) <<'EOF'\n(.*?)\nEOF\n",d,re.S):
    p=os.path.join(sys.argv[1],f);os.makedirs(os.path.dirname(p),exist_ok=True)
    if f.endswith('table.css'): c=c.replace('~','#table ')
    open(p,'w').write(c+'\n');print(f,len(c))
