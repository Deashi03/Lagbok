import os as _os
SRC=_os.environ.get('FORESKRIFTER_SRC','/tmp/src')  # mapp med hämtade PDF-filer (se dl.py)
ROOT=_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
import sys,re,os;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import tab2,apply_tab
PDF=SRC+'/pol/pdf/PMFS-2026-23__g0.pdf';key='PMFS-2026-23'
imgdir=ROOT+'/data/foreskrifter/'+key.lower()
HEAD=re.compile(r'Uniformsplagg|Tjänstetecken')
T=tab2.tables(PDF,range(10,30),imgdir,HEAD)
def tabs(sel):return apply_tab.merged([t for t in T if sel(t[0],t[1])])
cats=[('Tröjor',lambda p,y:10<=p<=12),('Skjortor',lambda p,y:p in(13,14) or p==15 and y<200),('Byxor',lambda p,y:p==15 and y>200),('Kostym',lambda p,y:16<=p<=18),('Ytterplagg',lambda p,y:p==19 or p==20 and y<300),('Huvudbonader',lambda p,y:p==20 and y>300 or p==21 and y<300)]
s8=[]
for c,sel in cats:s8+=['▪ '+c]+tabs(sel)
fot=tabs(lambda p,y:p==21 and y>300 or p==22);s13=tabs(lambda p,y:p==23);s14=tabs(lambda p,y:p>=24)
p=ROOT+'/scripts/foreskrifter/texter/'+key+'.txt'
L=open(p,encoding='utf-8').read().split('\n')
def idx(pref,start=0):return next(i for i in range(start,len(L)) if L[i].startswith(pref))
i8=idx('§ 8 {');i9h=idx('# Bärande av vissa religiöst');ifh=idx('# Fotbeklädnader');i13h=idx('# Varselplagg');i13=idx('§ 13');i14h=idx('# Tjänstetecken',i13);i14=idx('§ 14');i10k=idx('= 10 kap.')
J=lambda a:'\n\n'.join(a).split('\n')
new=L[:i8+2]+['']+J(s8)+['']+L[i9h:ifh]+['# Fotbeklädnader   <<I9.5>>','','§ -']+J(fot)+['']+L[i13h:i13+2]+['']+J(s13)+['']+L[i14h:i14+4]+['']+J(s14)+['']+L[i10k:]
a=apply_tab.words('\n'.join(L[i8:i10k]));b=apply_tab.words('\n'.join(new[i8:len(new)-(len(L)-i10k)]))
print('saknas',dict(a-b));print('nytt',dict(b-a));print(tab2.MERGED)
open(p,'w',encoding='utf-8').write('\n'.join(new))
