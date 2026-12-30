import sys,re,collections;sys.path.insert(0,'/tmp/work')
import pdfplumber,build,tabtxt
PDF='/tmp/src/pol/pdf/PMFS-2026-18__g0.pdf'
def cell(c):
    if not c:return ''
    c=re.sub(r'\u00ad[ \t]*\n[ \t]*','\x01\n',c).replace('\u00ad','-')
    out=[]
    for ln in c.split('\n'):
        ln=ln.strip()
        if not ln:continue
        if not out:out.append(ln);continue
        p=out[-1]
        if p.endswith('\x01'):
            p=p[:-1]
            out[-1]=p+('-'+ln if re.search(r'[/A-ZÅÄÖ]$',p) or re.match(r'[/A-ZÅÄÖ0-9]',ln) or re.match(r'(och|eller)\b',ln) else ln);continue
        if re.search(r'[.:]$',p) and re.match(r'[A-ZÅÄÖ*]',ln) and not re.search(r'\b(max|ca|t\.ex|bl\.a|m\.m|stf|Kungl)\.$',p):out.append(ln)
        else:out[-1]=build.join(p,ln)
    t=' ¦ '.join(out).replace('\x01','')
    t=re.sub(r'([b-df-hj-np-tv-xz])\1\1',r'\1\1',t)
    return re.sub(r'[ \t]+',' ',t).strip()
T=[]
with pdfplumber.open(PDF) as pdf:
    for i in range(4,40):
        for t in pdf.pages[i-1].find_tables():
            T.append((i,t.bbox[1],[[cell(c) for c in row] for row in t.extract()]))
HEAD=re.compile(r'^(Tjänstegrad|Funktionsbeteckning \(exempel\)|Identifikations- eller|Emblem, knapp eller|Behörighetstecken \(exempel\)|Utbildningstecken \(exempel\)|Sambandsmärkning \(exempel\)|Utmärkelsetecken$|Uniformspersedel$|Tjänstetecken/persedel)')
def rows(sel):
    o=[]
    for pg,y,rs in T:
        if not sel(pg,y):continue
        for r in rs:
            if HEAD.match(r[0]) and len(r[0])<60:continue
            r=[c for c in r if c]
            if not r:continue
            o.append(r[0])
            if len(r)>1:o.append(' ¦ '.join(r[1:]))
    return o
G={('6','5'):lambda p,y:p<=8,('6','8'):lambda p,y:p in(9,10) or p==11 and y<200,('6','10'):lambda p,y:p==11 and y>200 or p==12 and y<300,
('6','11'):lambda p,y:p==12 and y>300 or p==13 or p==14 and y<200,('6','13'):lambda p,y:p==14 and y>200,('6','17'):lambda p,y:p==15,('6','20'):lambda p,y:p in(16,17),
('7','4'):lambda p,y:p==18,('8','3'):lambda p,y:p in(19,20),('8','4'):lambda p,y:p==21,('8','5'):lambda p,y:p==22 and y<200,('8','7'):lambda p,y:p==22 and y>200 or 23<=p<=25,
('8','12'):lambda p,y:26<=p<=29,('8','13'):lambda p,y:p==30,('8','14'):lambda p,y:p==31 and y<200,('8','15'):lambda p,y:p==31 and y>200 or 32<=p<=35,('8','16'):lambda p,y:p==36,
('8','18'):lambda p,y:p in(37,38) or p==39 and y<200,('8','19'):lambda p,y:p==39 and y>200}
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
    out=[];i=0;kap=None;W=lambda s:collections.Counter(re.findall(r'[A-Za-zÅÄÖåäöé]{4,}',s.replace('- ','')))
    while i<len(L):
        l=L[i];m=re.match(r'= (\d+) kap',l)
        if m:kap=m[1]
        m=re.match(r'§ (\d+)',l)
        if m and (kap,m[1]) in G:
            out.append(l);i+=1
            # behåll inledande stycken utan tabellrester
            while i<len(L) and not real(i) and not L[i].startswith('# ') and '¦' not in L[i] and L[i].strip()!='§ -':
                out.append(L[i]);i+=1
            j=i
            while j<len(L) and not real(j):j+=1
            old='\n'.join(L[i:j]);new=rows(G[(kap,m[1])])
            lost=W(old)-W('\n'.join(new))
            lost={k:v for k,v in lost.items() if k not in('bäras','eller','exempel','Uniformspersedel','persedeln')}
            print(kap,m[1],'rader',len(new)//2,'| saknas:',' '.join(list(lost)[:40]))
            while out and not out[-1].strip():out.pop()
            out+=['']+'\n\n'.join(new).split('\n')+['']
            i=j;continue
        out.append(l);i+=1
    if '-w' in sys.argv:open(p,'w',encoding='utf-8').write('\n'.join(out))
