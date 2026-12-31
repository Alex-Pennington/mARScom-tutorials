"""Run keyboard, playback, mobile, layout and practice checks in Chromium."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import sys
doc=Path(__file__).resolve().parent/'public/index.html'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    errors=[]
    for mobile in (False,True):
        ctx=b.new_context(viewport=dict(width=390,height=844) if mobile else dict(width=1366,height=768),
                          has_touch=mobile,is_mobile=mobile,reduced_motion='reduce' if mobile else 'no-preference')
        t=ctx.new_page()
        t.set_default_timeout(4500)
        t.on('pageerror',lambda e:errors.append(str(e)))
        requests=[]
        t.on('request',lambda r:requests.append(r.url[:80]))
        if len(sys.argv)>1:
            t.goto(sys.argv[1])
        else:
            ctx.set_offline(True)
            t.set_content(doc.read_text())
        ev=t.evaluate
        ev('document.fonts.ready')
        t.wait_for_function("voice.readyState>=2")
        assert ev("shotNodes.length===7 && shotNodes.every(n=>n.naturalWidth===1920 && n.naturalHeight===1080) && !playing && voice.paused && voice.duration>=65")
        assert ev("zoom")!=mobile
        click=t.tap if mobile else t.click
        click('#toggle')
        t.wait_for_function("playing && position>.4")
        click('#toggle')
        now=ev("position")
        t.wait_for_timeout(175)
        assert ev('position')==now and ev("voice.paused")
        click('#mute')
        assert ev('voice.muted')
        click('#speed')
        assert ev('voice.playbackRate')==1.25
        click('#zoom')
        assert ev("zoom")==mobile
        click('#zoom')
        click('#mute')
        click('#next')
        assert ev('step===1 && shown===1')
        click('#prev')
        assert ev('step===0 && shown===0')
        for i in range(7):
            click('#steps button:nth-child('+str(i+1)+')')
            assert ev("step===shown && shown==="+str(i))
        click('#inspect')
        assert ev("modal.open && $('body').querySelector('img').naturalWidth===1920")
        click('#close')
        click('#read')
        assert ev("modal.open && $('body').querySelectorAll('h3').length===7 && $('body').textContent.includes('the practice store answers')")
        click('#close')
        if not mobile:
            click('#help')
            assert ev("modal.open && $('body').textContent.includes('Automatic zoom')")
            t.keyboard.press('Escape')
            click('#fullBtn')
            t.wait_for_function('document.fullscreenElement')
            click('#fullBtn')
            t.wait_for_function('!document.fullscreenElement')
        ev("$('seek').value=4.5; $('seek').dispatchEvent(new Event('input'))")
        assert ev("step===4 && position>41 && position<41.2 && $('text').textContent.includes('can still transmit')")
        ev('seek(10.55)')
        click('#toggle')
        t.wait_for_function("step===1 && shown===1 && position>11")
        click('#guide')
        assert ev("voice.paused && modal.open && $('body').querySelectorAll('li').length===6 && $('body').textContent.includes('No radio was keyed.')")
        click('#close')
        t.wait_for_function("playing && position>11.4")
        ev("seek(64.6)")
        t.wait_for_function("!playing && position===65 && $('toggle').title==='Replay'")
        assert ev("!$('done').hidden && $('point').hidden")
        click('#toggle')
        t.wait_for_function("playing && position<1")
        click('#try')
        assert ev('!playing && voice.paused && step===0 && trying')
        t.keyboard.press('y')
        assert ev('step===0')
        for i,k in enumerate(['F8','t','t','y','t','y']):
            assert ev("$('practiceKey').querySelector('kbd').textContent")==k
            if mobile:
                click('#practiceKey')
            else:
                t.keyboard.press(k)
            assert ev('step===shown && step==='+str(i+1))
        assert ev("!$('done').hidden && $('stepTitle').textContent.includes('complete')")
        click('#practiceKey')
        assert ev("step===0")
        click('#watch')
        assert ev("!trying && position===0 && !playing")
        for w,h in [(320,640),(375,810),(390,844),(650,820),(720,960),(960,1100),(1024,768),(1280,720),(1366,768),(1440,900),(1920,1080)]:
            t.set_viewport_size(dict(width=w,height=h))
            for mode in ('true','false'):
                ev('setMode('+mode+')')
                bounds=ev("""()=>[0,12.1,19.8,29.5,36.45,42,53.8,62.4].map((v,i)=>{
                    practiceIndex=Math.min(6,i);render(v);
                    const control=$('toggle').getBoundingClientRect(), txt=$('text').getBoundingClientRect();
                    return [document.documentElement.scrollWidth,txt.bottom-document.querySelector('.paper').getBoundingClientRect().bottom,control.bottom]
                })""")
                assert all(row[0]<=w+1 and row[1]<=1 for row in bounds),(w,mode,bounds)
                if w>=1024 or w==390:
                    assert max(row[2] for row in bounds)<=h,(w,mode,bounds)
        assert not errors,errors
        assert len(requests)<=int(len(sys.argv)>1),requests
        print('PASS', 'Touch' if mobile else 'Keyboard', '· playback · practice · dialogs · viewport sizes · no external resources',flush=True)
        ctx.close()
    b.close()
