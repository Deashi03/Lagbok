import json,sys,re,glob,os
def val(x):
    m=re.match(r'(\d+)(?: ([a-z]))?',x);return int(m.group(1))*30+(ord(m.group(2))-96 if m.group(2) else 0)
for f in sorted(glob.glob('/tmp/work/out/*.json')):
    key=os.path.basename(f)[:-5]
    if len(sys.argv)>1 and not re.search(sys.argv[1],key):continue
    o=json.load(open(f));msgs=[]
    if not o['preamble']:msgs.append('ingen ingress')
    if not o['transitions']:msgs.append('inget ikraftträdande')
    for ch in o['chapters']:
        last=0;nums=[]
        for it in ch['items']:
            if it['type']!='para':continue
            if it.get('unnumbered'):msgs.append('onumrerad i kap %s: %s'%(ch['number'],it['text'][:60].replace('\n',' ')));continue
            v=val(it['number'])
            if last and (v<=last or v-last>30):msgs.append('hopp kap %s: efter %s kommer %s'%(ch['number'],nums[-1],it['number']))
            if not last and it['number']!='1':msgs.append('kap %s börjar med %s §'%(ch['number'],it['number']))
            last=v;nums.append(it['number'])
            ps=it['text'].split('\n\n')
            for pi,p in enumerate(ps):
                nxt=ps[pi+1] if pi+1<len(ps) else ''
                if re.match(r'^[a-zåäö]',p) and not re.match(r'^[a-zåäö]\)|^[a-z]\. ',p) and '\n' not in p:msgs.append('gement stycke %s:%s: %s'%(ch['number'],it['number'],p[:50]))
                if len(p)>1800:msgs.append('långt stycke %s:%s (%d)'%(ch['number'],it['number'],len(p)))
                if not re.search(r'[.:;,!?)”"⁰¹²³⁴⁵⁶⁷⁸⁹]$|\b(och|eller|samt)$',p) and p!='Allmänna råd' and '\n' not in p and not re.match(r'^(\d{1,2}[.)]|[a-zåäö]\)|[–•\-]) ',nxt) and '\n' not in nxt:msgs.append('öppet slut %s:%s: …%s'%(ch['number'],it['number'],p[-45:]))
            if not it['text'].strip():msgs.append('tom § %s:%s'%(ch['number'],it['number']))
    print('%s: %d'%(key,len(msgs)))
    for m in msgs[:int(os.environ.get('N','12'))]:print('    '+m)
