"""Build one self-contained, network-free copy of the prototype."""
import base64, hashlib, json, mimetypes
from pathlib import Path

root=Path(__file__).resolve().parent
src=root/'source'
def uri(file):
    return 'data:'+mimetypes.guess_type(file)[0]+';base64,'+base64.b64encode(file.read_bytes()).decode()
def embed(data):
    return json.dumps(data,separators=(',',':')).replace('<','\\u003c')

lesson=json.loads((src/'lesson.json').read_text())
for frame in lesson['frames']:
    file=src/'screens'/(frame['id']+'.png')
    assert hashlib.sha256(file.read_bytes()).hexdigest()==frame['sha256']
    frame['image']=uri(file)
fonts=''
for file in sorted((src/'type').glob('*.woff2')):
    family,weight=file.stem.rsplit('-',1)
    fonts+=f"@font-face{{font-family:{family};font-weight:{weight};src:url({uri(file)}) format('woff2')}}\n"
notices='\n'.join(file.read_text() for file in sorted((src/'type').glob('*.txt')))
out=(root/'template.html').read_text().replace('/*FONTS*/',fonts).replace('/*NOTICES*/','/*'+notices+'*/')
for name,file in [('POINT','point.jpg'),('DONE','done.jpg'),('VOICE','technician.mp3')]:
    out=out.replace('@'+name+'@',uri(src/file))
out=out.replace('/*STYLE*/',(root/'player.css').read_text()).replace('/*LESSON*/',embed(lesson)).replace('/*SCRIPT*/',(root/'player.js').read_text())
(root/'public').mkdir(exist_ok=True)
(root/'public/index.html').write_text(out)
