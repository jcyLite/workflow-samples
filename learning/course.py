from pathlib import Path
import zipfile,html
d=Path(__file__).resolve().parent
s=[html.escape(i) for i in (d/'extracted.txt').read_text().splitlines()]
assert s[3:6]==['Item','Expected','Received']
def row(i,tag='td'):return '<tr>'+''.join(f'<{tag}>{x}</{tag}>' for x in s[i:i+3])+'</tr>'
table=row(3,'th')+row(6)+row(9)+row(12)
template=(d/'course.tpl').read_text()
page=template.replace('@table',table).replace('@action',' '.join(s[16:18]))
for i in [0,1,2,15]:page=page.replace(f'@s{i}@',s[i])
(d/'course/index.html').write_text(page)
with zipfile.ZipFile(d/'receiving.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
 for f in ['imsmanifest.xml','index.html']:z.write(d/'course'/f,f)
