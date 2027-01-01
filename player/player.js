'use strict';

// The transport and share controls follow mARScom-recordings d21a02c.
const byId = id => document.getElementById(id);
const video = byId('film');
const player = byId('player');
const library = byId('library');
const seek = byId('seek');
const list = byId('list');
const query = byId('query');
const modes = [...byId('modes').children];
const compact = matchMedia('(max-width: 879px)');
const singlePanel = () => embedded && compact.matches;

const params = new URLSearchParams(location.search);
const embedded = window.self !== window.top || params.get('embed') === '1';
document.documentElement.classList.toggle('embed', embedded);

const pad = n => String(n).padStart(2, '0');
const clock = n => pad(Math.floor(n / 60)) + ':' + pad(Math.floor(n) % 60);
const currentIndex = (items, t) => items.findLastIndex(item => item.start <= t + .002);
const now = () => waitingAt ?? video.currentTime;
const clamp = n => Math.max(0, Math.min(item.duration, n));
const rows = new Map();
let item, selected, track, waitingAt, active, loadingTimer;
let transcript = [], mode = 1, chapter = -1, lastVolume = 1, captions = false;
let controller, blobUrl, playRequested = false;

function icon(button, symbol, label) {
  button.querySelector('use').setAttribute('href', '#' + symbol);
  button.title = label;
  button.setAttribute('aria-label', label);
}

function artwork(style) {
  const block = document.createElement('span');
  block.className = 'art ' + (style || 'station');
  block.innerHTML = '<span class="disc"></span>';
  if (style !== 'keys') {
    const image = new Image();
    image.alt = '';
    image.src = style === 'tester' ? 'done.jpg' : 'point.jpg';
    block.firstChild.append(image);
  }
  return block;
}

byId('count').textContent = videos.length;
byId('length').textContent = clock(videos.reduce((sum, v) => sum + v.duration, 0)) + ' total';
const choices = videos.map((v, i) => {
  const button = document.createElement('button');
  button.className = 'video';
  button.innerHTML = '<span class="thumb" aria-hidden="true"></span><span><span class="label"><svg aria-hidden="true"><use href="#wave"/></svg><span></span><time></time></span></span>';
  button.firstChild.append(artwork(v.art));
  button.querySelector('.label span').textContent = v.topic;
  button.querySelector('time').textContent = clock(v.duration);
  button.lastChild.append(v.title);
  button.onclick = () => {
    if (i === selected) toggle();
    else choose(i, 0, true);
  };
  library.append(button);
  return button;
});

function showRow(row, container) {
  if (!row || !container.clientHeight) return;
  const top = row.offsetTop;
  if (top < container.scrollTop || top + row.offsetHeight > container.scrollTop + container.clientHeight) {
    container.scrollTop = top - (container.clientHeight - row.offsetHeight) / 2;
  }
}

function choose(index, initialChapter, autoplay) {
  controller?.abort();
  controller = null;
  playRequested = false;
  video.pause();
  video.removeAttribute('src');
  video.replaceChildren();
  video.load();
  if (blobUrl) URL.revokeObjectURL(blobUrl);
  blobUrl = null;
  item = videos[index];
  selected = index;
  chapter = -1;
  transcript = [];
  const start = item.chapters[initialChapter] || item.chapters[0];
  waitingAt = start.start;
  document.title = item.title + ' · ' + item.series;
  video.setAttribute('aria-label', item.title);
  byId('poster').hidden = false;
  byId('problem').hidden = true;
  spinner(false);
  byId('cover').replaceChildren(artwork(item.art));
  byId('series').textContent = waitingAt ? item.topic + ' · Chapter ' + pad(initialChapter + 1) : item.series;
  const h1 = document.querySelector('h1');
  h1.textContent = waitingAt ? start.name : item.title;
  h1.className = h1.textContent.length > 32 ? 'small' : h1.textContent.length > 15 ? 'long' : '';
  byId('watch').lastChild.textContent = waitingAt ? 'Play from here' : 'Play tutorial';
  byId('runtime').textContent = clock(Math.round(waitingAt || item.duration));
  byId('total').textContent = clock(item.duration);
  byId('description').textContent = item.summary;
  byId('context').textContent = byId('version').textContent = item.context || item.series;
  byId('current-title').textContent = item.title;
  byId('full-film').href = byId('fallback').href = item.mp4;
  byId('full-film').lastChild.textContent = 'MP4 · ' + item.mb + ' MB';
  byId('english').href = item.captions;
  byId('english').download = item.id + '.en.vtt';
  choices.forEach((b,i) => {
    if (i === index) b.setAttribute('aria-current','true');
    else b.removeAttribute('aria-current');
  });
  showRow(choices[index], library);
  const next = byId('next-video');
  next.hidden = index === videos.length - 1;
  next.setAttribute('aria-label', 'Next video');
  next.title = videos[index + 1]?.title || '';
  modes[1].firstElementChild.textContent = item.chapters.length;
  seek.max = item.duration;
  byId('divisions').replaceChildren();
  for (const {start} of item.chapters.slice(1)) {
    const marker = document.createElement('i');
    marker.style.left = (100 * start / item.duration) + '%';
    byId('divisions').append(marker);
  }
  // The same native WebVTT track supplies captions and the time-linked transcript.
  track = document.createElement('track');
  track.kind = 'captions';
  track.label = 'English';
  track.srclang = 'en';
  track.src = item.captions;
  track.onload = event => {
    if (event.target !== track) return;
    transcript = Array.from(track.track.cues, cue => ({
      start:cue.startTime, end:cue.endTime, name:cue.text.replace(/\n/g, ' ')
    }));
    if (mode === 2) render();
  };
  track.onerror = event => {
    if (event.target === track && mode === 2) render();
  };
  video.append(track);
  track.track.mode = captions ? 'showing' : 'hidden';
  query.value = '';
  byId('filter').hidden = true;
  byId('modes').hidden = false;
  selectMode(singlePanel() && !waitingAt ? 0 : 1);
  sync();
  if (autoplay) {
    if (!embedded) history.replaceState(null, '', '?video=' + item.id);
    go(0, true);
  }
}

byId('next-video').onclick = () => choose(selected + 1, 0, true);
byId('cc').onclick = () => {
  captions = !captions;
  track.track.mode = captions ? 'showing' : 'hidden';
  byId('cc').setAttribute('aria-pressed', String(captions));
};

function render() {
  const filter = query.value.trim().toLowerCase();
  rows.clear();
  active = null;
  const fragment = document.createDocumentFragment();
  const cues = mode === 2 ? transcript : item.chapters;
  cues.forEach((cue, i) => {
    const time = clock(Math.round(cue.start));
    if (![cue.name, pad(i+1), time].join(' ').toLowerCase().includes(filter)) return;
    const row = document.createElement('button');
    row.className = 'cue';
    row.innerHTML = '<span class="index"></span><span></span><time></time>';
    row.firstChild.textContent = row.dataset.num = pad(i + 1);
    row.children[1].textContent = cue.name;
    row.lastChild.textContent = time;
    row.onclick = () => go(cue.start, true);
    fragment.append(row);
    rows.set(cue, row);
  });
  if (!rows.size) {
    const message = document.createElement('p');
    message.className = 'empty';
    message.textContent = mode === 2 && !transcript.length ?
      (track.readyState === 3 ? 'Transcript unavailable.' : 'Loading transcript…') : 'No matches.';
    fragment.append(message);
  }
  list.classList.toggle('speech', mode === 2);
  list.replaceChildren(fragment);
  list.scrollTop = 0;
  markCue();
}

function markCue() {
  const cues = mode === 2 ? transcript : item.chapters;
  const entry = cues[currentIndex(cues, now())];
  const row = entry && (mode !== 2 || now() < entry.end) ? rows.get(entry) : null;
  if (active === row) return;
  if (active) {
    active.removeAttribute('aria-current');
    active.firstChild.textContent = active.dataset.num;
  }
  active = row;
  if (!active) return;
  active.setAttribute('aria-current', 'true');
  active.firstChild.innerHTML = '<svg aria-hidden="true"><use href="#wave"/></svg>';
  if (!query.value && !list.hidden) showRow(active, list);
}
new ResizeObserver(() => {
  showRow(active, list);
  showRow(choices[selected], library);
}).observe(list);

function sync() {
  const t = now();
  const i = Math.max(0, currentIndex(item.chapters, t));
  if (i !== chapter) {
    chapter = i;
    byId('position').textContent = 'Chapter ' + pad(i + 1) + '  /  ' + item.chapters[i].name;
    byId('prev').disabled = !i;
    byId('skip').disabled = i === item.chapters.length - 1;
  }
  seek.value = t;
  byId('fill').style.width = (100 * t / item.duration) + '%';
  byId('elapsed').textContent = clock(waitingAt === null ? t : Math.round(t));
  seek.setAttribute('aria-valuetext', clock(t) + ' · ' + item.chapters[i].name);
  markCue();
}

function selectMode(i) {
  mode = i;
  modes.forEach((button, j) => button.setAttribute('aria-pressed', String(i === j)));
  library.hidden = singlePanel() && i !== 0;
  list.hidden = byId('find').hidden = i === 0;
  if (i === 0) {
    showRow(choices[selected], library);
    return;
  }
  const label = i === 2 ? 'Transcript' : 'Chapters';
  list.setAttribute('aria-label', label);
  query.placeholder = byId('find').title = 'Search ' + label.toLowerCase();
  for (const element of [query, byId('find')]) element.setAttribute('aria-label', query.placeholder);
  render();
}
modes.forEach((button, i) => button.onclick = () => selectMode(i));
compact.onchange = () => {
  if (embedded) {
    search(false);
    selectMode(!singlePanel() && mode === 0 ? 1 : mode);
  }
};
function search(open) {
  byId('filter').hidden = !open;
  byId('find').hidden = byId('modes').hidden = open;
  if (open) query.focus();
  else {
    query.value = '';
    render();
  }
}
byId('find').onclick = () => search(true);
byId('clear').onclick = () => { search(false); byId('find').focus(); };
query.oninput = render;

function spinner(show) {
  clearTimeout(loadingTimer);
  byId('loading').hidden = true;
  if (show) loadingTimer = setTimeout(() => { byId('loading').hidden = false; }, 300);
}

function failed() {
  spinner(false);
  byId('problem').hidden = false;
  playRequested = false;
}

function play() {
  video.play().catch(error => {
    if (error.name === 'AbortError') return;
    if (error.name === 'NotAllowedError') {
      spinner(false);
      byId('poster').hidden = false;
    }
    else failed();
  });
}

async function loadMovie() {
  const loading = controller = new AbortController();
  const {signal} = loading;
  spinner(true);
  try {
    // Pages supports seeking by byte range. A plain local HTTP server may not.
    let src = item.mp4;
    const info = await fetch(src, {method:'HEAD', signal});
    if (!info.ok && info.status !== 405) throw new Error('Missing film');
    if (info.ok && info.headers.get('Accept-Ranges') !== 'bytes') {
      const response = await fetch(src, {signal});
      if (!response.ok) throw new Error('Missing film');
      const bytes = await response.blob();
      if (signal.aborted) return;
      src = blobUrl = URL.createObjectURL(bytes);
    }
    if (signal.aborted) return;
    video.src = src;
    video.preload = 'auto';
    if (playRequested) play();
  } catch (error) {
    if (!signal.aborted) failed();
  } finally {
    if (controller === loading) controller = null;
  }
}

function go(seconds, autoplay) {
  byId('poster').hidden = true;
  byId('problem').hidden = true;
  if (video.error) {
    video.removeAttribute('src');
    if (blobUrl) URL.revokeObjectURL(blobUrl);
    blobUrl = null;
  }
  if (video.readyState < 1) waitingAt = clamp(seconds);
  else {
    waitingAt = null;
    video.currentTime = clamp(seconds);
  }
  if (autoplay) playRequested = true;
  if (!video.hasAttribute('src')) {
    if (!controller) loadMovie();
  } else if (autoplay) play();
  sync();
}

function toggle() {
  if (document.activeElement === byId('watch')) player.focus({preventScroll:true});
  if (video.hasAttribute('src')) byId('poster').hidden = true;
  if (!video.paused || (controller && playRequested)) {
    playRequested = false;
    video.pause();
  } else if (!video.hasAttribute('src') || video.error || video.ended) go(video.ended ? 0 : now(), true);
  else play();
}

video.onloadedmetadata = () => {
  if (waitingAt !== null) {
    const seconds = waitingAt;
    waitingAt = null;
    if (seconds) video.currentTime = seconds;
  }
  video.playbackRate = Number(byId('speed').value);
  sync();
};
video.onplay = () => icon(byId('toggle'), 'pause', 'Pause');
video.onpause = () => icon(byId('toggle'), 'play', 'Play');
video.onwaiting = () => spinner(true);
video.oncanplay = video.onplaying = () => spinner(false);
video.onerror = failed;
video.ontimeupdate = video.onseeked = sync;
video.onended = sync;
byId('poster').onclick = byId('toggle').onclick = video.onclick = toggle;
byId('retry').onclick = () => go(now(), true);
byId('prev').onclick = () => go(item.chapters[chapter - 1].start, true);
byId('skip').onclick = () => go(item.chapters[chapter + 1].start, true);
seek.oninput = () => go(Number(seek.value), false);
seek.onpointermove = event => {
  if (event.pointerType !== 'mouse') return;
  const hint = byId('hint');
  const box = seek.getBoundingClientRect();
  const x = event.clientX - box.left;
  const seconds = clamp(item.duration * (x - 6) / (box.width - 12));
  const i = currentIndex(item.chapters, seconds);
  hint.textContent = clock(seconds) + ' · ' + item.chapters[i].name;
  hint.hidden = false;
  hint.style.left = Math.max(0, Math.min(x - hint.offsetWidth / 2, box.width - hint.offsetWidth - 12)) + 'px';
};
seek.onpointerleave = () => { byId('hint').hidden = true; };

function mute() {
  if (video.volume === 0) {
    video.volume = lastVolume;
    video.muted = false;
  } else video.muted = !video.muted;
}
byId('level').oninput = e => {
  video.muted = false;
  video.volume = Number(e.target.value);
};
byId('volume').onclick = mute;
video.onvolumechange = () => {
  const silent = video.muted || !video.volume;
  if (video.volume) lastVolume = video.volume;
  icon(byId('volume'), silent ? 'muted' : 'speaker', silent ? 'Unmute' : 'Mute');
  byId('level').value = silent ? 0 : video.volume;
};
byId('speed').onchange = e => {
  video.defaultPlaybackRate = video.playbackRate = Number(e.target.value);
  e.target.nextElementSibling.textContent = e.target.selectedOptions[0].textContent;
};

const full = byId('fullscreen');
if (!document.fullscreenEnabled && !video.webkitEnterFullscreen) full.hidden = true;
full.onclick = async () => {
  try {
    if (document.fullscreenElement) await document.exitFullscreen();
    else if (document.fullscreenEnabled) await player.requestFullscreen();
    else {
      if (!video.hasAttribute('src')) go(now(), true);
      if (video.readyState >= 1) video.webkitEnterFullscreen();
      else video.addEventListener('loadedmetadata', () => video.webkitEnterFullscreen(), {once: true});
    }
  } catch {
    full.hidden = true;
  }
};
document.onfullscreenchange = () => {
  if (document.fullscreenElement) icon(full, 'shrink', 'Exit fullscreen');
  else icon(full, 'expand', 'Fullscreen');
};
const files = byId('files');
function downloads(open) {
  files.hidden = !open;
  byId('open-download').setAttribute('aria-expanded', String(open));
}
byId('open-download').onclick = () => downloads(files.hidden);
document.addEventListener('click', e => {
  if (!e.target.closest('#open-download')) downloads(false);
});
document.addEventListener('focusin', e => {
  if (!e.target.closest('.downloads')) downloads(false);
});
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && !files.hidden) {
    downloads(false);
    byId('open-download').focus();
  } else if (e.key === 'Escape' && !byId('filter').hidden) search(false);
  if (e.altKey || e.metaKey || e.ctrlKey || e.target.closest('input,select,textarea,dialog,button,a')) return;
  switch (e.key.toLowerCase()) {
    case ' ': case 'k': toggle(); break;
    case 'm': mute(); break;
    case 'c': byId('cc').click(); break;
    case 'f': full.click(); break;
    case 'arrowleft': go(now() - 5, false); break;
    case 'arrowright': go(now() + 5, false); break;
    default: return;
  }
  e.preventDefault();
});

const sharing = byId('sharing');
let sharedChapter;
function links() {
  const base = new URL('./', location.href).href;
  const start = byId('specific').checked ? '&chapter=' + (sharedChapter + 1) : '';
  const selection = 'video=' + item.id + start;
  byId('url').value = base + '?' + selection;
  const embed = base + '?embed=1&amp;' + selection.replace('&', '&amp;');
  byId('snippet').value = '<iframe id="player" class="marscom-player" src="' + embed + '" title="mARScom tutorials" width="100%" height="760" loading="lazy" allow="fullscreen; clipboard-write" allowfullscreen></iframe>';
  byId('notice').textContent = '';
}
byId('open-share').onclick = () => {
  sharedChapter = chapter;
  byId('specific').checked = sharedChapter !== 0;
  byId('specific').nextElementSibling.textContent = 'Start at chapter ' + pad(chapter + 1) + ' · ' + item.chapters[chapter].name;
  links();
  sharing.showModal();
};
byId('specific').onchange = links;
byId('dismiss').onclick = () => sharing.close();
sharing.onclick = e => { if (e.target === sharing) sharing.close(); };
for (const button of document.querySelectorAll('.copy')) {
  button.onclick = async () => {
    const field = byId(button.dataset.copy);
    try {
      await navigator.clipboard.writeText(field.value);
      byId('notice').textContent = field.id === 'url' ? 'Link copied.' : 'Iframe copied.';
    } catch {
      field.select();
      byId('notice').textContent = 'Copy the selected text with your device’s copy command.';
    }
  };
}

const initialIndex = videos.findIndex(entry => entry.id === params.get('video'));
const start = initialIndex < 0 && params.has('video') ? 0 : Number(params.get('chapter')) - 1;
choose(Math.max(0, initialIndex), start, false);
