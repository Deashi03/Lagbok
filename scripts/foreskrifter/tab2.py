"""Linjerade tabeller ur PDF -> tabellmarkup med bilder (beskurna ur sidan).
Markup (ett stycke, en rad per tabellrad):  |! rubrik | rubrik {2} |   /   | cell | cell |
I en cell: ' ¶ ' nytt stycke, ' ¦ ' radbrytning, stycke som börjar med ▫ = underrubrik, [bild:sökväg@bredd]."""
import sys,re,os,subprocess,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import pdfplumber,build
from PIL import Image
RES=200
_pages={}
def page_img(pdf_path,n):
    k=(pdf_path,n)
    if k not in _pages:
        pg=os.path.join(__import__('tempfile').gettempdir(),'foreskrifter-sidor');os.makedirs(pg,exist_ok=True);out=os.path.join(pg,'%s-%d'%(os.path.basename(pdf_path),n))
        if not os.path.exists(out+'.png'):subprocess.run(['pdftoppm','-r',str(RES),'-f',str(n),'-l',str(n),'-png','-singlefile',pdf_path,out],check=True)
        _pages[k]=Image.open(out+'.png').convert('RGB')
    return _pages[k]
def crop(pdf_path,n,bbox,dest,pad=2):
    im=page_img(pdf_path,n);s=RES/72
    x0,y0,x1,y1=bbox;box=(max(0,int((x0-pad)*s)),max(0,int((y0-pad)*s)),min(im.width,int((x1+pad)*s)),min(im.height,int((y1+pad)*s)))
    c=im.crop(box);os.makedirs(os.path.dirname(dest),exist_ok=True);c.save(dest,'WEBP',quality=82,method=6)
    return round((x1-x0+2*pad)*1.4)
def jn(a,b):
    if a.endswith('\u00ad'):
        a=a[:-1]
        return a+('-'+b if re.search(r'[/A-ZÅÄÖ]$',a) or re.match(r'[/A-ZÅÄÖ0-9]',b) or re.match(r'(och|eller)\b',b) else b)
    m=re.search(r'([A-Za-zÅÄÖåäöé]+)[-\u2010\u2011–]$',a);m2=re.match(r'[a-zåäöé]+',b)
    if m and m2 and not build.KEEP_NEXT.match(b):
        if a.endswith('–') or not (m.group(1).isupper() and len(m.group(1))>1 or (m.group(1)+'-'+m2.group(0)).lower() in build.KEEPH):return a[:-1]+b
    if m and re.match(r'[A-ZÅÄÖ]+\b',b) and m.group(1).isupper() and len(m.group(1))>2:return a[:-1]+b
    return build.join(a,b)
def fin(t):
    t=t.replace('\u00ad','-').replace('\u2010','-').replace('\u2011','-').replace('|','/')
    t=re.sub(r'([b-df-hj-np-tv-xz])\1\1',r'\1\1',t)
    t=re.sub(r'ORD-?\s?NINGS-?\s?VAKT','ORDNINGSVAKT',t);t=re.sub(r'([a-zåäö])– ([a-zåäö])',r'\1\2',t)
    return re.sub(r'[ \t]+',' ',t).strip()
NOGFX=False
def graphics(p,c):
    if NOGFX:return []
    """Bildytor i cellen: grupper av bilder/kurvor/linjer som inte är cellens ramlinjer."""
    x0,y0,x1,y1=c;obs=[]
    for o in list(p.images)+list(p.curves)+list(p.rects)+list(p.lines):
        a,b,cc,d=o['x0'],o['top'],o['x1'],o['bottom']
        if cc<x0+0.5 or a>x1-0.5 or d<y0+0.5 or b>y1-0.5:continue
        touch=a<x0+1.2 or cc>x1-1.2 or b<y0+1.2 or d>y1-1.2
        if touch:
            # ramlinjer och ytor som hör till andra celler räknas inte; fyllda ytor i cellen gör det
            if min(cc-a,d-b)<8 or o.get('object_type')!='rect' or not o.get('fill') or a<x0-2 or cc>x1+2 or b<y0-2 or d>y1+2:continue
            a,b,cc,d=max(a,x0+0.6),max(b,y0+0.6),min(cc,x1-0.6),min(d,y1-0.6)
        if (cc-a)<1 and (d-b)<1:continue
        obs.append([a,b,cc,d])
    obs.sort(key=lambda o:o[1]);cl=[]
    for o in obs:
        if cl and o[1]<=cl[-1][3]+5:cl[-1]=[min(cl[-1][0],o[0]),cl[-1][1],max(cl[-1][2],o[2]),max(cl[-1][3],o[3])]
        else:cl.append(o[:])
    return [g for g in cl if g[2]-g[0]>8 and g[3]-g[1]>8]
def cell_blocks(p,c,imgdir,pdf_path,pn,counter,sub):
    gs=graphics(p,c)
    ws=p.crop(c).extract_words(keep_blank_chars=False,y_tolerance=2)
    L=[]
    for w in sorted(ws,key=lambda w:(round(w['bottom']),w['x0'])):
        if L and abs(L[-1][0]-w['bottom'])<3:L[-1][1].append(w)
        else:L.append([w['bottom'],[w]])
    items=[]  # (y, kind, value)
    inside=lambda w,g:g[1]-1<=(w['top']+w['bottom'])/2<=g[3]+1 and g[0]-1<=(w['x0']+w['x1'])/2<=g[2]+1
    for g in gs:
        # text som ligger i bilden hör till bilden; text strax bredvid i höjdled vidgar inte bilden
        counter[0]+=1;name='p%d-%d.webp'%(pn,counter[0]);w=crop(pdf_path,pn,g,os.path.join(imgdir,name))
        items.append((g[1],'img','[bild:%s/%s@%d]'%(os.path.basename(imgdir),name,w)))
    raw=[];prev=None
    for b,wl in L:
        wl=[w for w in wl if not any(inside(w,g) for g in gs)]
        if not wl:continue
        t=' '.join(w['text'] for w in sorted(wl,key=lambda w:w['x0'])).strip()
        if not t:continue
        top=min(w['top'] for w in wl)
        cont=bool(raw) and (re.search(r'[-\u2010\u2011\u00ad–,]$',raw[-1][1][-1]) or re.match(r'[a-zåäö(]',t))
        hy=bool(raw) and bool(re.search(r'[A-Za-zåäöÅÄÖ][-\u2010\u2011\u00ad–]$',raw[-1][1][-1])) and b-prev<40
        brk=prev is None or (b-prev>13.4 and not hy) or (any(prev<g[1]<b for g in gs) and not cont)
        if brk:raw.append([top,[t]])
        else:raw[-1][1].append(t)
        prev=b
    for top,bl in raw:
        if sub and len(bl)==1 and len(bl[0])<34 and not re.search(r'[.:;,\u00ad-]$',bl[0]) and re.match(r'[A-ZÅÄÖ]',bl[0]) and re.search(r'm/\d\d|^[A-ZÅÄÖ][a-zåäö-]+(, [a-zåäöA-Z-]+)*$',bl[0]) and not re.match(r'(Får|Ska|Se|Finns|Bör|Om|När|Vid|Generellt|Mörkblå|Svart|Svarta|Vit|Blå)\b',bl[0]) and (top,bl) is not raw[-1]:
            items.append((top,'txt','▫ '+fin(bl[0])));continue
        if sub and len(bl)>1 and len(bl[0])<34 and not re.search(r'[.:;,\u00ad-]$',bl[0]) and re.match(r'[A-ZÅÄÖ]',bl[0]) and re.match(r'[A-ZÅÄÖ]',bl[1]) and not re.match(r'(Får|Ska|Se|Finns|Bör|Om|När|Vid|Generellt)\b',bl[0]):
            items.append((top,'txt','▫ '+fin(bl[0])));bl=bl[1:];top+=1
        out=[]
        for t in bl:
            dash=re.match(r'\u00ad\s+',t)
            if dash:out.append('– '+t[dash.end():])
            elif re.match(r'\d{1,2}\.\s',t) and out:out.append(t)
            elif not out:out.append(t)
            else:out[-1]=jn(out[-1],t)
        items.append((top,'txt',' ¦ '.join(fin(x) for x in out)))
    items.sort(key=lambda x:x[0])
    return ' ¶ '.join(v for _,_,v in items)
MERGED=[]
def tables(pdf_path,pages,imgdir,headre=None,sel=None,merge=True):
    """Ger [(sida, y, [markuprader])]."""
    res=[];counter=[0]
    with pdfplumber.open(pdf_path) as pdf:
        for pn in pages:
            p=pdf.pages[pn-1];counter[0]=0
            for t in p.find_tables():
                if sel and not sel(pn,t.bbox[1]):continue
                ncol=max(len(r.cells) for r in t.rows);lines=[]
                for r in t.rows:
                    cells=[]
                    for k,c in enumerate(r.cells):
                        cells.append('' if c is None else cell_blocks(p,c,imgdir,pdf_path,pn,counter,k>0))
                    head=bool(headre and cells and headre.match(cells[0]) and len(cells[0])<70)
                    if head:
                        # tom rubrikcell efter en rubrik = sammanslagen cell
                        hc=[];
                        for x in cells:
                            if x or not hc:hc.append([x,1])
                            else:hc[-1][1]+=1
                        lines.append('|! '+' | '.join(re.sub(r'^▫ ','',x)+(' {%d}'%n if n>1 else '') for x,n in hc)+' |')
                    elif lines and not lines[-1].startswith('|!') and cells[0] and not any(cells[1:]) and ncol>1 and merge:
                        prev=lines[-1][2:-2].split(' | ');prev[0]=(prev[0]+' ¶ '+cells[0]).strip(' ¶');lines[-1]='| '+' | '.join(prev)+' |';MERGED.append((pn,cells[0][:40]))
                    else:lines.append('| '+' | '.join(cells)+' |')
                res.append((pn,t.bbox[1],lines))
    return res
if __name__=='__main__':
    for pn,y,ls in tables(sys.argv[1],[int(x) for x in sys.argv[2].split(',')],sys.argv[3],re.compile(sys.argv[4]) if len(sys.argv)>4 else None):
        print('==',pn,round(y));print('\n'.join(l[:400] for l in ls))
