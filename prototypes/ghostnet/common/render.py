"""Render the selected timeline from a loopback server at the project root."""
import argparse
import base64
from pathlib import Path
import subprocess
import time
import wave

import numpy as np
from playwright.sync_api import sync_playwright

FPS = 24
ROOT = 'http://127.0.0.1:4244'


def stage(browser, film):
    page = browser.new_page(viewport={'width': 1920, 'height': 1080})
    page.goto(f'{ROOT}/common/stage.html?film={film}')
    page.evaluate('document.fonts.ready')
    page.evaluate('Promise.all(Array.from(document.images,i=>i.decode()))')
    with wave.open(f'{film}/narration.wav') as w:
        assert w.getframerate() == 48000 and w.getnchannels() == 1
        assert w.getnframes() == page.evaluate('times.at(-1)') * 48000
        samples = np.frombuffer(w.readframes(w.getnframes()), dtype='<i2').astype(float)
        rms = np.sqrt(np.mean(samples.reshape((-1,2400))**2, axis=1))
        meter = np.minimum(1, rms / 1950).round(2)
    page.evaluate('arr=>window.meter=arr', meter.tolist())
    return page


def render(page, film, proof):
    motion, duration = page.evaluate('[moves,times.at(-1)]')
    cdp = page.context.new_cdp_session(page)
    def frame(t):
        page.evaluate('t=>render(t)',t)
        shot = cdp.send('Page.captureScreenshot', {
            'format':'jpeg', 'quality':96, 'optimizeForSpeed':True, 'fromSurface':True
        })
        return base64.b64decode(shot['data'])
    if proof:
        for t in proof:
            (film / f'proof-{t:06.2f}.jpg').write_bytes(frame(t))
        return
    cmd = ['ffmpeg','-v','error','-y','-threads','2','-f','image2pipe','-framerate',str(FPS),
           '-vcodec','mjpeg','-i','pipe:0','-an','-c:v','libx264','-threads','3','-preset',
           'veryfast','-crf','15','-pix_fmt','yuv420p','-g','48',str(film/'picture.mp4')]
    now = time.monotonic()
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as enc:
        for i in range(duration*FPS):
            t = i/FPS
            if i%3 == 0 or any(a<=t<=z for a,z in motion):
                jpg = frame(t)
            enc.stdin.write(jpg)
            if i%(10*FPS) == 0:
                print(t, round(time.monotonic()-now,2), flush=True)
        enc.stdin.close()
        assert enc.wait() == 0


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('film', choices=['first-five','alpha'])
    parser.add_argument('--proof', nargs='+', type=float)
    args = parser.parse_args()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
        render(stage(browser,args.film), Path(args.film), args.proof)
        browser.close()
