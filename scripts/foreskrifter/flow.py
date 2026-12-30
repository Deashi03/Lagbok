"""Sidor ur PDF -> löpande stycken med tabeller och bilder på sin plats (för bilagor)."""
import sys,re,os,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import pdfplumber,tab2
def font(ws):
    c=collections.Counter()
    for w in ws:c[re.sub(r'^[A-Z]{6}\+','',w['fontname'])]+=len(w['text'])
    return c.most_common(1)[0][0]
def boxes_cluster(obs,gap=10):
    cl=[list(o) for o in obs];ch=True
    while ch:
        ch=False;out=[]
        for o in cl:
            for q in out:
                if o[0]<=q[2]+gap and q[0]<=o[2]+gap and o[1]<=q[3]+gap and q[1]<=o[3]+gap:
                    q[0]=min(q[0],o[0]);q[1]=min(q[1],o[1]);q[2]=max(q[2],o[2]);q[3]=max(q[3],o[3]);ch=True;break
            else:out.append(o)
        cl=out
    return cl
def page_flow(pdf_path,p,pn,imgdir,hdr,headre=None,top=40,bottom=None,counter=None,figgap=10,minfig=14,tabimg=False,pageoff=0):
    H=p.height;bottom=bottom or H-45;els=[]
    counter=counter or [0]
    # tabeller
    tb=[]
    for t in p.find_tables():
        cells=[c for r in t.rows for c in r.cells if c]
        if len(t.rows)<1 or len(cells)<2:continue
        tb.append(t)
    figs_from_tables=[]
    for t in tb[:]:
        txt=[(p.crop(c).extract_text() or '').strip() for r in t.rows for c in r.cells if c]
        if sum(1 for x in txt if x)<max(2,0.25*len(txt)):figs_from_tables.append(list(t.bbox));tb.remove(t)
    intab=lambda x,y:any(t.bbox[0]-1<=x<=t.bbox[2]+1 and t.bbox[1]-1<=y<=t.bbox[3]+1 for t in tb)
    # bilder utanför tabeller
    obs=[]
    for o in list(p.images)+list(p.curves)+list(p.rects)+list(p.lines):
        a,b,c,d=o['x0'],o['top'],o['x1'],o['bottom']
        if b<top-5 or d>bottom+5:continue
        if intab((a+c)/2,(b+d)/2):continue
        if o.get('object_type')=='line' or min(c-a,d-b)<1.2:
            if max(c-a,d-b)>150 and min(c-a,d-b)<1.2:continue   # avskiljande linjer
        if c-a>p.width*0.95 and d-b>H*0.9:continue
        obs.append([a,b,c,d])
    figs=[f for f in boxes_cluster(obs+figs_from_tables,figgap) if f[2]-f[0]>minfig and f[3]-f[1]>minfig]
    words=p.extract_words(keep_blank_chars=False,y_tolerance=2,extra_attrs=['fontname','size'])
    words=[w for w in words if top<=w['bottom'] and w['top']<=bottom and not intab((w['x0']+w['x1'])/2,(w['top']+w['bottom'])/2)]
    infig=lambda w,f,m=2:f[0]-m<=(w['x0']+w['x1'])/2<=f[2]+m and f[1]-m<=(w['top']+w['bottom'])/2<=f[3]+m
    for f in figs:
        ch=True
        while ch:
            ch=False
            for w in words:
                if infig(w,f) and (w['x0']<f[0] or w['x1']>f[2] or w['top']<f[1] or w['bottom']>f[3]) and w['x1']-w['x0']<80:
                    f[0]=min(f[0],w['x0']);f[1]=min(f[1],w['top']);f[2]=max(f[2],w['x1']);f[3]=max(f[3],w['bottom']);ch=True
    words=[w for w in words if not any(infig(w,f) for f in figs)]
    for f in figs:
        counter[0]+=1;name='b%d-%d.webp'%(pn,counter[0]);wd=tab2.crop(pdf_path,pn,f,os.path.join(imgdir,name),pad=3)
        els.append((f[1],'fig','[bild:%s/%s@%d]'%(os.path.basename(imgdir),name,min(wd,360))))
    for t in tb:
        lines=[]
        for r in t.rows:
            tab2.NOGFX=not tabimg
            cells=['' if c is None else tab2.cell_blocks(p,c,imgdir,pdf_path,pn,counter,False) for c in r.cells]
            tab2.NOGFX=False
            cells=[re.sub(r'^▫ ','',x) for x in cells]
            rw=[w for c in r.cells if c for w in p.crop(c).extract_words(extra_attrs=['fontname'])]
            head=bool(headre and cells and headre.match(cells[0])) or (r is t.rows[0] and len(t.rows)>1 and bool(rw) and all('Bold' in w['fontname'] for w in rw))
            lines.append(('|! ' if head else '| ')+' | '.join(cells)+' |')
        els.append((t.bbox[1],'tab','\n'.join(lines)))
    # textrader
    thin=[o for o in list(p.lines)+list(p.rects) if o['bottom']-o['top']<1.6]
    L=[]
    for w in sorted(words,key=lambda w:(round(w['bottom']),w['x0'])):
        if L and abs(L[-1]['b']-w['bottom'])<3:L[-1]['ws'].append(w)
        else:L.append({'b':w['bottom'],'ws':[w]})
    rows=[]
    for l in L:
        ws=sorted(l['ws'],key=lambda w:w['x0'])
        if l['b']>H-110 and ws:
            for k in (0,-1):
                if ws and ws[k]['text']==str(pn+pageoff) and (len(ws)==1 or (ws[1]['x0']-ws[0]['x1']>12 if k==0 else ws[-1]['x0']-ws[-2]['x1']>12)):
                    ws.pop(k);break
        if not ws:continue
        t=''
        for i,w in enumerate(ws):t+=('' if i==0 or w['x0']-ws[i-1]['x1']<0.8 else ' ')+w['text']
        t=re.sub(r'(?<=[a-zåäö0-9)]) (?=[.,;:](\s|$))','',t)
        # sidhuvud i marginalen
        ws2=[w for w in ws];t2=t
        if hdr and hdr in t:
            t2=t.replace(hdr,'').strip();ws2=[w for w in ws if w['text'] not in hdr.split()] or ws
            if not t2:continue
        if re.fullmatch(r'\d{1,3}',t2) and (l['b']>H-110 or l['b']<60):continue
        rx0,rx1=ws2[0]['x0'],ws2[-1]['x1']
        ul=any(o['bottom']-o['top']<1.6 and l['b']-2<=o['top']<=l['b']+3.5 and abs(o['x0']-rx0)<3 and o['x1']-o['x0']>0.8*(rx1-rx0) and o['x1']<rx1+4 for o in thin)
        rows.append({'b':l['b'],'top':min(w['top'] for w in ws2),'x0':ws2[0]['x0'],'x1':ws2[-1]['x1'],'t':t2,'bold':'Bold' in font(ws2),'ital':ul or 'Ital' in font(ws2) or 'Obl' in font(ws2),'size':max(w['size'] for w in ws2)})
    if rows:
        left=collections.Counter(round(r['x0']) for r in rows).most_common(1)[0][0]
        right=max(r['x1'] for r in rows)
        paras=[];prev=None
        for r in rows:
            ind=r['x0']-left
            new=prev is None or r['bold']!=prev['bold'] or (r['ital']!=prev['ital'] and (r['ital'] or prev['x1']<right-25 or len(prev['t'])<60) and r['x0']-left<30 and re.match(r'[A-ZÅÄÖ0-9]',r['t'])) or r['b']-prev['b']>1.45*max(r['size'],9)*1.0+3 or (4<ind<30 and prev['x0']-left<4 and not re.search(r'[-\u00ad\u2010]$',prev['t'])) or re.match(r'(–|−|-|•|\d+\.|[a-z]\))\s',r['t']) or (prev['x1']<right-60 and re.search(r'[.:]$',prev['t']) and re.match(r'[A-ZÅÄÖ0-9]',r['t']))
            if r['bold'] and prev is not None and prev['bold'] and r['b']-prev['b']<16 and not re.match(r'\d+(\.\d+)* [A-ZÅÄÖ]',r['t']):new=False
            if r['bold'] and re.match(r'\d+(\.\d+)* [A-ZÅÄÖ]',r['t']):new=True
            if new:paras.append({'top':r['top'],'lines':[r['t']],'bold':r['bold'],'ital':r['ital']})
            else:
                paras[-1]['lines'].append(r['t'])
                if not r['ital']:paras[-1]['ital']=False
            prev=r
        for pa in paras:
            t=''
            for ln in pa['lines']:t=tab2.jn(t,ln) if t else ln
            t=tab2.fin(t)
            t=re.sub(r'^([•–]) ([a-zåäö]) (?=[a-zåäö]{2})',r'\1 \2',t)
            els.append((pa['top'],'head' if pa['bold'] and len(t)<120 else 'sub' if pa['ital'] and len(t)<110 and not re.search(r'[.;,]$',t) else 'txt',t))
    els.sort(key=lambda e:e[0])
    return els
def run(pdf_path,pages,imgdir,hdr,headre=None,**kw):
    out=[]
    with pdfplumber.open(pdf_path) as pdf:
        for pn in pages:
            out.append((pn,page_flow(pdf_path,pdf.pages[pn-1],pn,imgdir,hdr,headre,**kw)))
    return out
def to_text(flow,joinpages=True):
    """Stycken; text som fortsätter över sidbrytning fogas ihop."""
    res=[]
    for pn,els in flow:
        first=True
        for y,k,t in els:
            if k=='head' and re.match(r'(Bild|Tabell|Figur) \d+$',t):res.append(t)
            elif k=='head':res.append('▪ '+t)
            elif k=='sub':res.append('▫ '+t)
            elif k=='txt' and first and joinpages and res and not res[-1].startswith(('▪','|','[bild')) and not re.search(r'[.:;!?]$',res[-1]) and re.match(r'[a-zåäö(]',t):res[-1]=tab2.jn(res[-1],t)
            else:res.append(t)
            if k=='txt':first=False
    return res
if __name__=='__main__':
    fl=run(sys.argv[1],[int(x) for x in sys.argv[2].split(',')],sys.argv[3],sys.argv[4] if len(sys.argv)>4 else '')
    for t in to_text(fl):print(t[:300]);print()
