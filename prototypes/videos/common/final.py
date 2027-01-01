"""Package a chaptered MP4 and build its standalone review player."""
import argparse
from pathlib import Path
import json
import re
import subprocess

from render import ROOT, sync_playwright


def package(film):
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path='/usr/bin/chromium', args=['--no-sandbox'])
        p = b.new_page()
        p.goto(f'{ROOT}/common/stage.html?film={film}')
        title, times, names = p.evaluate('[title,times,names]')
        b.close()
    movie = title.replace(' ', '-') + '.mp4'
    assert len(names) == len(times)-1
    meta = [';FFMETADATA1', f'title={title}', 'comment=mARScom tutorials | Test version · candidate 11 screens | No radio connected']
    for name, start, end in zip(names, times, times[1:]):
        meta.extend(['[CHAPTER]', 'TIMEBASE=1/1000', f'START={round(start*1000)}',
                     f'END={round(end*1000)}', f'title={name}'])
    (film / 'marker.txt').write_text('\n'.join(meta)+'\n')
    captions = (film / 'english.srt').read_text().strip()
    vtt = re.sub(r'(?<=\d\d:\d\d:\d\d),(?=\d{3})', '.', captions)
    review = film / 'review'
    (review / 'english.vtt').write_text('WEBVTT\n\n'+vtt+'\n')
    html = Path('meet/review/index.html').read_text()
    html = html.replace('Meet mARScom',title).replace('Meet-mARScom.mp4',movie)
    html = re.sub(r'const times=\[.*?\]', 'const times='+json.dumps(times[:-1]),html)
    html = re.sub(r'const tabs=\[.*?\]', 'const tabs='+json.dumps(names),html)
    (review / 'index.html').write_text(html)
    subprocess.run(['ffmpeg','-v','error','-y','-i','picture.mp4','-i','narration.wav',
                    '-i','english.srt','-f','ffmetadata','-i','marker.txt','-map_metadata','3',
                    '-map_chapters','3','-map','0:v','-map','1:a','-map','2:s','-c:v','copy',
                    '-c:a','aac','-b:a','160k','-ar','48000','-c:s','mov_text',
                    '-metadata:s:s:0','language=eng','-metadata:s:a:0','language=eng',
                    '-disposition:s:0','0','-movflags','+faststart','review/'+movie],
                   cwd=film, check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-ss','1','-i',str(review / movie),
                    '-frames:v','1','-q:v','2',str(review / 'poster.jpg')],check=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('film', choices=['first-five','alpha'])
    package(Path(parser.parse_args().film))
