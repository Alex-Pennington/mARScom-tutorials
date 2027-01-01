import numpy as np,wave,json
from pathlib import Path
from playwright.sync_api import sync_playwright
def start(b):
 p=b.new_page(viewport={'width':1920,'height':1080})
 p.on('pageerror',lambda m:print(m,flush=True))
 p.goto('http://127.0.0.1:4244/meet/film/meet.html')
 p.evaluate('document.fonts.ready')
 p.evaluate('Promise.all(Array.from(document.images,i=>i.decode()))')
 with wave.open('narration.wav') as w:
  f=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(float).reshape((-1,2400))
  meter=np.minimum(1,np.sqrt(np.mean(f*f,axis=1))/1950).round(2)
 p.evaluate('arr=>window.meter=arr',meter.tolist())
 return p
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
  p=start(b)
  for t in (0.75,3.23,9,18,27,32.9,37.9,41,46,56.7,61.65,64,70,78):
   p.evaluate('t=>render(t)',t)
   print(t,p.evaluate("""[document.body.scrollWidth,document.body.scrollHeight,$('steps').getBoundingClientRect().bottom,$('text').getBoundingClientRect().bottom-$('stage').getBoundingClientRect().bottom]"""))
   p.screenshot(path=f'frame{t}.png')
