// Open the built Web client on a core's web port, go to one screen, press ?, and print what the
// Guide screen draws as one JSON object. Usage: node browse.mjs <web-copy> <base-url> <screen-id>
// <web-copy> is the disposable Web copy (its node_modules hold Playwright). Nothing here sends a call
// that writes: the client only reads (guide_help, settings reads). Never aim it at a station.
import { pathToFileURL } from 'node:url';
import path from 'node:path';

const [webCopy, base, screen] = process.argv.slice(2);
const { chromium } = await import(pathToFileURL(path.join(path.resolve(webCopy), 'node_modules/@playwright/test/index.mjs')).href);
const browser = await chromium.launch(process.env.GALE_CHROME ? { executablePath: process.env.GALE_CHROME } : {});
const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
const guideCalls = [];
page.on('websocket', (ws) => ws.on('framesent', (f) => {
  try { const r = JSON.parse(String(f.payload)); if (r.cmd === 'guide_help') guideCalls.push(r); } catch { /* not JSON */ }
}));
const out = { screen };
try {
  await page.goto(base + '/');
  // The core is answering when the status strip names the station (the sheet's words for the link differ by language).
  await page.waitForFunction(() => (document.querySelector('[data-testid="station"]')?.textContent ?? '').trim() !== '', null, { timeout: 15000 });
  // The keys that reach each screen in Web's keymap (e2e-real specs use the same ones); Station layer is F8.
  const KEYS = { 'MSG-INBOX': ['m'], 'MSG-OUTBOX': ['o'], TUNER: ['F8', 'l'] };
  if (!KEYS[screen]) throw new Error(`no key sequence for ${screen}`);
  for (const k of KEYS[screen]) await page.keyboard.press(k);
  await page.getByTestId('screen-id').filter({ hasText: screen }).waitFor({ timeout: 10000 });
  out.screenId = await page.getByTestId('screen-id').textContent();
  await page.keyboard.press('?');
  const shown = page.getByTestId('guide-page');
  await shown.waitFor({ timeout: 10000 });
  out.dataPage = await shown.getAttribute('data-page');
  out.text = await shown.textContent();
  out.guideHelpSent = guideCalls.at(-1) ?? null;
} catch (e) {
  out.error = String(e).split('\n')[0];
}
await browser.close();
console.log(JSON.stringify(out));
