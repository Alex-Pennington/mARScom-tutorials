"""Render the same seven-step lesson as an MP4 with selectable English captions."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import base64, subprocess, time, os
ROOT=Path(__file__).resolve().parent
os.chdir(ROOT)
fps=24
movie=ROOT/'public'/'T02-Practice-traffic.mp4'
with sync_playwright() as engine:
    browser=engine.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1440,'height':810},device_scale_factor=4/3,reduced_motion='no-preference')
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto('http://127.0.0.1:3000/?film')
    page.evaluate('document.fonts.ready')
    page.evaluate('Promise.all(Array.from(document.images, p=>p.decode()))')
    assert page.evaluate('movie && zoom && document.body.scrollHeight === 810')
    cdp=page.context.new_cdp_session(page)
    start=time.monotonic()
    cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','image2pipe','-framerate',str(fps),'-vcodec','mjpeg','-i','pipe:0',
        '-i','source/technician.mp3','-i','source/english.srt','-map','0:v','-map','1:a','-map','2:s','-t','65',
        '-c:v','libx264','-threads','4','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',
        '-movflags','+faststart','-c:a','aac','-b:a','128k','-c:s','mov_text','-metadata:s:s:0','language=eng',
        '-disposition:s:0','0','-metadata','title=mARScom | T02 Practice with sample traffic',str(movie)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as ff:
        for i in range(65*fps):
            page.evaluate('t=>render(t)',i/fps)
            shot=cdp.send('Page.captureScreenshot',{'format':'jpeg','quality':96,'optimizeForSpeed':True,'fromSurface':True,
                      'captureBeyondViewport':True,'clip':dict(x=0,y=0,width=1440,height=810,scale=4/3)})
            ff.stdin.write(base64.b64decode(shot['data']))
            if i%(fps*10)==0:
                print(i//fps,'seconds of film in',round(time.monotonic()-start,1),'seconds',flush=True)
            assert not errors,errors
        ff.stdin.close()
        assert ff.wait()==0
    browser.close()
