from test import start,sync_playwright
import base64,subprocess,time
fps=24
duration=81
motion=[(0,7.3),(7.84,8.42),(9.55,9.94),(10.4,11.16),(11.73,12.15),(15.4,18.06),(19.25,21.5),(22.86,25.1),(28.72,33.23),(33.7,36.46),(37.67,40.39),(42.9,45.51),(49.02,52.46),(53.7,57.1),(57.25,59.35),(60.28,64.15),(67.18,68.4),(71.49,73.97),(74.87,75.65),(76.27,77.03)]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 page=start(b)
 errors=[]
 page.on('pageerror',lambda e: errors.append(e))
 c=page.context.new_cdp_session(page)
 cmd=['ffmpeg','-v','error','-y','-threads','2','-f','image2pipe','-framerate',str(fps),'-vcodec','mjpeg','-i','pipe:0','-an','-c:v','libx264','-threads','3','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-g','48','picture.mp4']
 now=time.monotonic()
 with subprocess.Popen(cmd,stdin=subprocess.PIPE) as enc:
  for i in range(duration*fps):
   t=i/fps
   if i%3==0 or any(a<=t<=z for a,z in motion):
    page.evaluate('t=>render(t)',t)
    shot=c.send('Page.captureScreenshot',{'format':'jpeg','quality':96,'optimizeForSpeed':True,'fromSurface':True})
    jpg=base64.b64decode(shot['data'])
   enc.stdin.write(jpg)
   if i%(10*fps)==0:print(round(t,2),round(time.monotonic()-now,2),flush=True)
   assert not errors,errors
  enc.stdin.close()
  assert enc.wait()==0
 b.close()
