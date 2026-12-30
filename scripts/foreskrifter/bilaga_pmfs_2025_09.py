import os as _os
SRC=_os.environ.get('FORESKRIFTER_SRC','/tmp/src')  # mapp med hämtade PDF-filer (se dl.py)
import sys,re,os
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import flow
R=__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__))))+'/';K='PMFS-2025-09'
f=R+'scripts/foreskrifter/texter/%s.txt'%K
s=open(f,encoding='utf-8').read()
i=s.index('@signature');sig=s[i:].split('\n')[0]
sig=sig[:sig.index(' / Bilaga –')]
fl=flow.run(SRC+'/pol/pdf/PMFS-2025-09__g0.pdf',list(range(4,25)),R+'data/foreskrifter/pmfs-2025-09','PMFS 2025:9')
ps=[t for t in flow.to_text(fl) if not t.startswith('Elanders')]
out=s[:i]+sig+'\n\n@appendix Bilaga – Polismyndighetens säkerhetsbestämmelser avseende utförande och besiktning av skjutbana\n'+'\n\n'.join(ps)+'\n'
open(f,'w',encoding='utf-8').write(out)
old=re.findall(r'\w+',s[i:].replace('\xad',''));new=re.findall(r'\w+',out[i:])
import collections
a=collections.Counter(old);b=collections.Counter(new)
print('saknas',dict(list((a-b).items())[:80]));print('nytt',dict(list((b-a).items())[:80]))
