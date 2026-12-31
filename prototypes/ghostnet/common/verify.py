"""Check the delivered film, stage layout and responsive player using the local server."""
import argparse
import json
import subprocess
from pathlib import Path

from render import ROOT, stage, sync_playwright


def verify(browser, film):
    stage_page = stage(browser,film)
    title, times, names, notes, cards = stage_page.evaluate('[title,times,names,notes,cards]')
    tests = [n[0]+.5 for n in notes] + [r[-1][0]+.45 for _,_,r in cards.values()]
    for at in tests:
        result = stage_page.evaluate("""t=>{
          render(t);
          const bounds=id=>$(id).getBoundingClientRect();
          return [bounds('steps').bottom<=1080,
                  bounds('text').bottom < bounds('stage').bottom-10,
                  bounds('rows').bottom <= bounds('view').bottom,
                  bounds('portrait').height>330,
                  !steps.some(s=>s.scrollWidth>s.clientWidth+1)];
        }""", at)
        assert all(result), (at, result)
    stage_page.close()
    movie = film/'review'/(title.replace(' ','-')+'.mp4')
    probe = json.loads(subprocess.check_output(['ffprobe','-v','error','-of','json',
                                               '-show_streams','-show_chapters',str(movie)]))
    v,a,s = probe['streams'][:3]
    assert [v['width'],v['height'],v['r_frame_rate']] == [1920,1080,'24/1']
    assert [v['codec_name'],a['codec_name'],s['codec_name']] == ['h264','aac','mov_text']
    assert abs(float(a['duration'])-times[-1])<.04 and int(v['nb_frames']) == times[-1]*24
    assert [c['tags']['title'] for c in probe['chapters']] == names
    assert [float(c['start_time']) for c in probe['chapters']] == times[:-1]
    subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(movie),'-f','null','-'],check=True)
    p = browser.new_page(viewport={'width':1366,'height':796})
    errors = []
    p.on('pageerror',lambda e:errors.append(e))
    p.set_default_timeout(10000)
    p.goto(f'{ROOT}/{film}/review/')
    p.wait_for_function('v.readyState>=1')
    p.evaluate('v.textTracks[0].mode="showing"')
    p.wait_for_function('v.textTracks[0].cues?.length>0')
    count = p.evaluate('v.textTracks[0].cues.length')
    assert count == (film / 'english.srt').read_text().count('-->')
    assert p.evaluate('v.duration') == times[-1]
    for w,h in [(1366,768),(820,768),(390,844)]:
        p.set_viewport_size(dict(width=w,height=h))
        assert p.evaluate('document.body.scrollWidth<=innerWidth')
        for i in [*range(len(names)-1,-1,-1)]:
            p.locator('button').nth(i).click()
            p.wait_for_function("""i=> v.currentTime>times[i]+.05 && v.currentTime<times[i]+2
               && !v.paused && !v.seeking && tabs[i].getAttribute('aria-current')==='true'""",arg=i)
            p.evaluate('v.pause()')
    assert not errors, errors
    print(f'{title} verified at {times[-1]}s, {len(names)} chapters and {count} captions')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('film', choices=['first-five','alpha'])
    args = parser.parse_args()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
        verify(browser,Path(args.film))
        browser.close()
