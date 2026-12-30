import sys,re,collections;sys.path.insert(0,'/tmp/work')
import pdfplumber,build
import fix18
PDF=fix18.PDF
def cell_lines(p,c):
    ws=p.crop(c).extract_words(keep_blank_chars=False,y_tolerance=2)
    L=[]
    for w in sorted(ws,key=lambda w:(round(w['bottom']),w['x0'])):
        if L and abs(L[-1][0]-w['bottom'])<3:L[-1][1].append(w)
        else:L.append([w['bottom'],[w]])
    return [(b,' '.join(w['text'] for w in sorted(ws,key=lambda w:w['x0']))) for b,ws in L]
def jn(a,b):
    if a.endswith('\u00ad'):
        a=a[:-1]
        return a+('-'+b if re.search(r'[/A-ZÅÄÖ]$',a) or re.match(r'[/A-ZÅÄÖ0-9]',b) or re.match(r'(och|eller)\b',b) else b)
    return build.join(a,b)
def fin(t):
    t=t.replace('\u00ad','-')
    t=re.sub(r'([b-df-hj-np-tv-xz])\1\1',r'\1\1',t)
    return re.sub(r'[ \t]+',' ',t).strip()
def blocks(p,c,sub=False):
    """Cellens text som block (delas vid större radavstånd); varje block en lista rader (strecksatser egna rader)."""
    raw=[];prev=None
    for b,t in cell_lines(p,c):
        t=t.strip()
        if not t:continue
        if prev is None or b-prev>13.4:raw.append([t])
        else:raw[-1].append(t)
        prev=b
    res=[]
    for bl in raw:
        if sub and len(bl)>1 and len(bl[0])<34 and not re.search(r'[.:;,\u00ad-]$',bl[0]) and re.match(r'[A-ZÅÄÖ]',bl[0]) and re.match(r'[A-ZÅÄÖ]',bl[1]) and not re.match(r'(Får|Ska|Se|Finns|Bör|Om|När|Vid|Generellt)\b',bl[0]):
            res.append('\x02'+fin(bl[0]));bl=bl[1:]
        out=[]
        for t in bl:
            dash=re.match(r'\u00ad\s+',t)
            if dash:out.append('– '+t[dash.end():])
            elif not out:out.append(t)
            else:out[-1]=jn(out[-1],t)
        res.append(' ¦ '.join(fin(x) for x in out))
    return res
def title_like(t):
    return len(t)<60 and not re.search(r'[.:;]$',t) and re.match(r'[A-ZÅÄÖ]',t) and ' ¦ ' not in t and not re.match(r'(Får|Ska|Se|Finns|Bör|Om|När|Vid)\b',t)
def table_rows(sel):
    o=[]
    with pdfplumber.open(PDF) as pdf:
        for i in range(4,40):
            p=pdf.pages[i-1]
            for t in p.find_tables():
                if not sel(i,t.bbox[1]):continue
                for row in t.rows:
                    cs=[c for c in row.cells if c]
                    B=[blocks(p,c,k>0) for k,c in enumerate(cs)]
                    B=[b for b in B if b]
                    if not B:continue
                    if fix18.HEAD.match(B[0][0]) and len(B[0][0])<60:continue
                    left=B[0];o.append('▪ '+left[0]);o+=left[1:]
                    for b in B[1:]:
                        for k,x in enumerate(b):
                            o.append('▫ '+x[1:] if x[0]=='\x02' else ('▫ '+x if title_like(x) and k+1<len(b) else x))
    return o
if __name__=='__main__':
    p='/home/user/Lagbok/scripts/foreskrifter/texter/PMFS-2026-18.txt'
    L=open(p,encoding='utf-8').read().split('\n')
    def real(i):
        l=L[i]
        if re.match(r'§ \d',l) or l.startswith('= ') or l.startswith('@'):return True
        if l.startswith('# '):
            j=i+1
            while j<len(L) and not L[j].strip():j+=1
            return bool(re.match(r'§ \d',L[j])) or (L[j].startswith('# ') and real(j))
        return False
    W=lambda s:collections.Counter(re.findall(r'[A-Za-zÅÄÖåäöé]{4,}',s))
    out=[];i=0;kap=None
    while i<len(L):
        l=L[i];m=re.match(r'= (\d+) kap',l)
        if m:kap=m[1]
        m=re.match(r'§ (\d+)',l)
        if m and (kap,m[1]) in fix18.G:
            old=fix18.rows(fix18.G[(kap,m[1])]);first=old[0]
            out.append(l);i+=1
            while L[i]!=first and L[i]!='[Bild: märke med texten X12]':out.append(L[i]);i+=1
            j=i
            while j<len(L) and not real(j):j+=1
            new=table_rows(fix18.G[(kap,m[1])])
            a=W('\n'.join(L[i:j]));b=W('\n'.join(new))
            print(kap,m[1],len(new),'saknas:',dict(a-b),'nytt:',dict(b-a))
            out+='\n\n'.join(new).split('\n')+['']
            i=j;continue
        out.append(l);i+=1
    if '-w' in sys.argv:open(p,'w',encoding='utf-8').write('\n'.join(out))
    else:
        print('\n\n'.join(table_rows(fix18.G[('8','3')]))[:2500])
