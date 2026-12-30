import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
import sys,os
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import flow,pdfplumber
def figs(pdf_path,pages,slug,**kw):
    d=ROOT+'/data/foreskrifter/'+slug;out=[]
    with pdfplumber.open(pdf_path) as pdf:
        for pn in pages:
            for y,k,t in flow.page_flow(pdf_path,pdf.pages[pn-1],pn,d,'',**kw):
                if k=='fig' or '[bild:' in t:out.append((pn,round(y),t[:200]))
    return out
if __name__=='__main__':
    for r in figs(sys.argv[1],[int(x) for x in sys.argv[2].split(',')],sys.argv[3],tabimg=len(sys.argv)>4):print(r)
