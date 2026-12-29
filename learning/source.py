from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor as C
from pathlib import Path
import pypdfium2 as pdf
from pypdf import PdfReader
import json
d=Path(__file__).resolve().parent
c=Canvas(str(d/'source.pdf'),pagesize=(600,490),invariant=True)
c.setTitle('Count what matters | A receiving check')
c.setAuthor('jcyLite')
def box(x,y,w,h,color):
 c.setFillColor(C(color));c.rect(x,y,w,h,stroke=0,fill=1)
ink='#123337';mint='#9ce3ba';dark='#0d6157'
def text(x,y,msg,size=14,col=ink,font='Helvetica'):
 c.setFillColor(C(col));c.setFont(font,size);c.drawString(x,y,msg)
box(0,0,600,490,'#f7f6ef')
box(0,335,600,155,ink)
text(38,447,'RECEIVING    /    PRACTICE  01',11,mint,'Courier-Bold')
text(38,395,'Count what matters',34,'#ffffff','Helvetica-Bold')
text(38,361,'A matching total can hide two inventory errors.',16,'#e8f8ed')
for n,(label,a,b) in enumerate([('Item','Expected','Received'),('Blue mugs','12','10'),('Red mugs','8','10'),('Total','20','20')]):
 y=282-n*38
 box(38,y-11,524,37,['#d7e6df','#ffffff','#ffffff','#ccf2dc'][n])
 for x,s in zip([52,274,432],[label,a,b]):text(x,y,s,14,ink,'Helvetica-Bold' if n in (0,3) else 'Helvetica')
text(38,123,'Before you accept a delivery',18,dark,'Helvetica-Bold')
text(38,93,'Compare each item against its expected quantity. Flag both the shortage')
text(38,72,'and the surplus. Ask for a recount before updating stock.')
text(38,26,'TRAINING SAMPLE    /    SYNTHETIC DATA',10,dark,'Courier')
text(520,26,'1 / 1',10,dark,'Courier')
c.save()
s=PdfReader(d/'source.pdf').pages[0].extract_text().strip()
(d/'extracted.txt').write_text(s+'\n')
print(s)
doc=pdf.PdfDocument(str(d/'source.pdf'))
doc[0].render(scale=1).to_pil().save('proof.png')
