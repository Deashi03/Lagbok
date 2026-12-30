"""Hela bilagesidor (blanketter, bilder) som bild, beskurna till innehållet."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import pdfplumber,tab2
from PIL import Image,ImageChops
def pagefig(pdf_path,pn,dest,top=58,bottom=52,side=20,res=150):
    import subprocess,tempfile
    if True:
        out=os.path.join(tempfile.mkdtemp(),'p')
        subprocess.run(['pdftoppm','-r',str(res),'-f',str(pn),'-l',str(pn),'-png','-singlefile',pdf_path,out],check=True)
        im=Image.open(out+'.png').convert('RGB');s=res/72.0
        # sidnummer (ensamt tal på egen rad) målas över
        from PIL import ImageDraw
        with pdfplumber.open(pdf_path) as d:
            ws=d.pages[pn-1].extract_words()
        dr=ImageDraw.Draw(im)
        for w in ws:
            if w['text'].isdigit() and len(w['text'])<=3 and not any(o is not w and abs(o['top']-w['top'])<6 and abs(o['x0']-w['x0'])<150 for o in ws) and int(w['text']) in (pn,pn-1,pn+1):
                dr.rectangle([w['x0']*s-3,w['top']*s-3,w['x1']*s+3,w['bottom']*s+3],fill='white')
        W,H=im.size;box=(int(side*s),int(top*s),W-int(side*s),H-int(bottom*s));im=im.crop(box)
        bg=Image.new('RGB',im.size,'white');bb=ImageChops.difference(im,bg).point(lambda v:255 if v>40 else 0).getbbox()
        if bb:im=im.crop((max(0,bb[0]-8),max(0,bb[1]-8),min(im.width,bb[2]+8),min(im.height,bb[3]+8)))
        os.makedirs(os.path.dirname(dest),exist_ok=True);im.save(dest,'WEBP',quality=80)
        return int(im.width/s*1.4)
