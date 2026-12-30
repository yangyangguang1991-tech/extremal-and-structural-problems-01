"""Generate the reading guide from the volume catalog and page index."""
import csv,io,json
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase.pdfmetrics import stringWidth
from pathlib import Path
def build(catalog,pages,volume):
    b=io.BytesIO()
    c=Canvas(b,pagesize=A4,invariant=1,pageCompression=1)
    c.setAuthor("Yang-Guang Yang")
    c.setTitle("ESP-01 | Guide to questions and articles")
    ink="#122c40"
    blue="#00675f"
    grey="#496276"
    sea="#d7ece9"
    labels={r['id']:r for r in catalog['entries']}
    repo=volume['repository']+'/blob/main/'
    def tx(x,y,v,f='Helvetica',size=10.5,color=ink,link=None):
        c.setFillColor(HexColor(color));c.setFont(f,size)
        c.drawString(x,y,v)
        w=stringWidth(v,f,size)
        if link:c.linkURL(link,(x,y-2,x+w,y+size),relative=0,thickness=0)
        if x+w>559:raise ValueError(v)
    def bar(y):
        c.setStrokeColor(HexColor(sea));c.setLineWidth(.85);c.line(42,y,552,y)
    def header(name):
        tx(43,797,'ESP-01     /     VOLUME I', 'Helvetica-Bold',9,blue)
        tx(434,797,'YANG-GUANG YANG','Helvetica',9,grey)
        bar(784)
        tx(43,747,name,'Times-Bold',24)
        bar(54)
        tx(43,36,'First edition     /     CC BY 4.0 for the text     /     MIT for the software','Helvetica',9,grey)
        tx(527,36,str(c.getPageNumber()),'Helvetica-Bold',9,blue)
    def wrap(x,y,t,f,pt,color,width,leading,link):
        line=''
        for s in t.split():
            if line and stringWidth(line+' '+s,f,pt)>width:
                tx(x,y,line,f,pt,color,link);y-=leading;line=''
            line=(line+' '+s).strip()
        if line:tx(x,y,line,f,pt,color,link);y-=leading
        return y
    header('Guide to the collection')
    tx(43,674,'Extremal and Structural','Times-Bold',29,ink)
    tx(43,638,'Problems, Volume I','Times-Bold',29,ink)
    tx(44,593,'62 questions     /     313 studies     /     374 articles','Helvetica-Bold',14,blue)
    bar(561)
    y=523
    for title,desc in [
        ('Find a question','The question index gives the first page of each group in the collected PDF. The article directory gives exact page spans. The page numbers refer to positions in the PDF viewer. Each article restarts its printed numbering at one.'),
        ('Read a study','Study identifiers begin with W. A combined study brings related arguments together and links to each contributing article. Article identifiers begin with A. Question pages link to supplementary proofs, data and programs.'),
        ('Reproduce a calculation','Each article directory contains the manuscript, TeX files, a bibliography and computation instructions. The question pages identify the assumptions and references. See REPRODUCING.md for supported runtimes and commands.'),
        ('Cite a result','Cite the article by author, exact title, identifier and repository link. Retain the references to earlier work. Numerical output addresses only the claims tested by the corresponding program.')]:
        tx(43,y,title,'Helvetica-Bold',12,blue)
        y=wrap(43,y-20,desc,'Helvetica',11,ink,490,15,None)-16
    tx(43,97,'Question catalog','Helvetica-Bold',10,blue,repo+'CATALOG.md')
    tx(195,97,'Study index','Helvetica-Bold',10,blue,repo+'Studies.md')
    tx(315,97,'Author ORCID','Helvetica-Bold',10,blue,'https://orcid.org/0000-0001-9236-7544')
    c.showPage()
    names=list(labels)
    for u in range(0,len(names),25):
        header('Questions')
        y=709
        for i in names[u:u+25]:
            a=labels[i]
            part=next(r for r in pages if r['Part']==i)
            tx(43,y,i[-3:],'Helvetica-Bold',10,blue)
            tx(83,y,a['title'],'Helvetica',10.5,ink,repo+a['path'])
            tx(517,y,part['First page'],'Helvetica',10,grey)
            if (names.index(i)+1)%5==0:bar(y-9)
            y-=25.5
        c.showPage()
    y=0
    prev=''
    for a in pages:
        i=a['Part']
        if y<135 or (i!=prev and y<159):
            if prev:c.showPage()
            header('Articles and page ranges')
            y=707;prev=''
        if i!=prev:
            bar(y+9)
            tx(43,y-7,i[-3:]+'   /   '+labels[i]['title'],'Helvetica-Bold',10.5,blue,repo+labels[i]['path'])
            y-=29;prev=i
        j=a['Article ID']
        tx(43,y,j[-4:],'Helvetica-Bold',9,grey)
        tx(490,y,a['First page']+' - '+a['Last page'],'Helvetica',9,grey)
        y=wrap(88,y,a['Title'],'Helvetica',10,ink,388,12.5,repo+'articles/'+j+'/paper.md')-7
    c.showPage();c.save()
    return b.getvalue()
if __name__=='__main__':
    d=Path(__file__).parent
    raw=build(json.loads((d/'catalog.json').read_text('utf8')),list(csv.DictReader((d/'indexes/Reading-order.csv').read_text('utf8').splitlines())),json.loads((d/'volume.json').read_text('utf8')))
    output=d/'Guide-rebuilt.pdf'
    with output.open('xb')as stream:stream.write(raw)
