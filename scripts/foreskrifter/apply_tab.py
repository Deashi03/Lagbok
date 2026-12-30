import sys,re,os,collections
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import tab2
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def merged(tabs):
    """Slår ihop tabeller som fortsätter på nästa sida (samma rubrikrad)."""
    out=[]
    for pn,y,ls in tabs:
        head=[l for l in ls if l.startswith('|!')]
        if out and head and out[-1]['head']==head:out[-1]['lines']+=[l for l in ls if not l.startswith('|!')]
        elif out and not head and out[-1]['ncol']==ls[0].count(' | '):out[-1]['lines']+=ls
        else:out.append({'head':head,'lines':list(ls),'ncol':ls[0].count(' | ') if not head else ls[-1].count(' | ')})
    return ['\n'.join(t['lines']) for t in out]
def words(s):
    s=re.sub(r'\[bild:[^\]]*\]',' ',s)
    return collections.Counter(re.findall(r'[A-Za-zÅÄÖåäöé]{4,}',s))
def run(key,pdf,groups,headre,write,fix=lambda s:s):
    slug=key.lower();imgdir=os.path.join(ROOT,'data/foreskrifter',slug)
    p=os.path.join(ROOT,'scripts/foreskrifter/texter',key+'.txt')
    L=open(p,encoding='utf-8').read().split('\n')
    def real(i):
        l=L[i]
        if re.match(r'§ \d',l) or l.startswith('= ') or l.startswith('@'):return True
        if l.startswith('# '):
            j=i+1
            while j<len(L) and not L[j].strip():j+=1
            return bool(re.match(r'§ \d',L[j])) or (L[j].startswith('# ') and real(j))
        return False
    out=[];i=0;kap='0'
    while i<len(L):
        l=L[i];m=re.match(r'= (\d+) kap',l)
        if m:kap=m[1]
        m=re.match(r'§ (\d+|-)',l) or re.match(r'@appendix (.+)',l)
        k=(kap,m[1]) if m else None
        if k in groups:
            pages,sel,start=groups[k]
            out.append(l);i+=1
            while not start(L[i]):out.append(L[i]);i+=1
            j=i
            while j<len(L) and not real(j):j+=1
            new=[fix(t) for t in merged(tab2.tables(pdf,pages,imgdir,headre,sel))]
            a=words('\n'.join(L[i:j]));b=words('\n'.join(new))
            print(k,'tabeller',len(new),'saknas:',dict(a-b),'nytt:',dict(b-a))
            out+='\n\n'.join(new).split('\n')+['']
            i=j;continue
        out.append(l);i+=1
    if write:open(p,'w',encoding='utf-8').write('\n'.join(out))
    if tab2.MERGED:print('sammanslagna rader:',tab2.MERGED)
