import os as _os
SRC=_os.environ.get('FORESKRIFTER_SRC','/tmp/src')  # mapp med hämtade PDF-filer (se dl.py)
import sys,re;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import apply_tab,uniformer_tabeller as fix18
G={}
PG={('6','5'):range(4,9),('6','8'):(9,10,11),('6','10'):(11,12),('6','11'):(12,13,14),('6','13'):(14,),('6','17'):(15,),('6','20'):(16,17),('7','4'):(18,),('8','3'):(19,20),('8','4'):(21,),('8','5'):(22,),('8','7'):(22,23,24,25),('8','12'):range(26,30),('8','13'):(30,),('8','14'):(31,),('8','15'):range(31,36),('8','16'):(36,),('8','18'):(37,38,39),('8','19'):(39,)}
st=lambda l:l.startswith(('▪','[Bild','|'))
for k,sel in fix18.G.items():G[k]=(PG[k],sel,st)
apply_tab.run('PMFS-2026-18',SRC+'/pol/pdf/PMFS-2026-18__g0.pdf',G,fix18.HEAD,'-w' in sys.argv,lambda s:s.replace('¶ X12 ','¶ '))
