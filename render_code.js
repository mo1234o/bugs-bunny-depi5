// render each js snippet as a vs-code-dark editor screenshot -> code_imgs/<key>.png
const fs = require('fs');
const path = require('path');
const puppeteer = require('puppeteer-core');

const EXE_CANDIDATES = [
  process.env.CHROME_PATH,
  'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
  'C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe',
  'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe',
  'C:\\Program Files\\Microsoft\\Edge\\Application\\msedge.exe',
].filter(Boolean);
const EXE = EXE_CANDIDATES.find(p => fs.existsSync(p));
if (!EXE) { console.error('NO CHROMIUM FOUND'); process.exit(1); }

const { renders } = JSON.parse(fs.readFileSync('code_manifest.json', 'utf8'));
fs.mkdirSync('code_imgs', { recursive: true });

const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

function tokenize(line) {
  const re = /(\/\/.*$)|('(?:[^'\\]|\\.)*'|"(?:[^"\\]|\\.)*")|\b(const|let|var|await|async|for|if|else|return|function|new|of|in|try|catch)\b|(\b\d+\b)/g;
  let out = '', pos = 0, m;
  while ((m = re.exec(line))) {
    if (m.index > pos) out += esc(line.slice(pos, m.index));
    const cls = m[1] ? 'cm' : m[2] ? 'st' : m[3] ? 'kw' : 'nm';
    out += `<span class="${cls}">${esc(m[0])}</span>`;
    pos = m.index + m[0].length;
  }
  return out + esc(line.slice(pos));
}

function html(fname, code) {
  const lines = code.split('\n');
  const body = lines.map((ln, i) => {
    const ind = ln.length - ln.trimStart().length;
    const guides = '│ '.repeat(Math.floor(ind / 2)) + ' '.repeat(ind % 2);
    const stripped = ln.trimStart();
    const content = stripped.trim().startsWith('//')
      ? `<span class="cm">${esc(stripped)}</span>`
      : guides.replace(/ /g, '&nbsp;') + (guides.includes('│') ? `<span class="gd">${esc(guides.replace(/ /g, ''))}</span>` : '') + tokenize(stripped);
    // simpler: guides colored then code
    const g = guides ? `<span class="gd">${esc(guides)}</span>` : '';
    const c = stripped.trim().startsWith('//') ? `<span class="cm">${esc(stripped)}</span>` : tokenize(stripped);
    return `<div class="ln"><span class="no">${String(i + 1).padStart(3)}</span><span class="pipe">|</span><span class="code">${g}${c}</span></div>`;
  }).join('');
  return `<!doctype html><html><head><meta charset="utf-8"><style>
    *{margin:0;padding:0;box-sizing:border-box}
    body{background:#1e1e1e;font-family:Consolas,'Courier New',monospace;font-size:13px;line-height:20px;width:760px}
    .tabbar{background:#2d2d2d;padding:0 10px;height:34px;display:flex;align-items:center;gap:6px;border-bottom:1px solid #1e1e1e}
    .tab{background:#1e1e1e;color:#9cdcfe;font-weight:700;padding:6px 12px;border-radius:4px 4px 0 0;font-size:12px}
    .tabx{color:#569cd6;font-size:13px}
    .rule{color:#444;padding:2px 10px;letter-spacing:1px;font-size:11px}
    .ln{display:flex;white-space:pre}
    .no{width:38px;text-align:right;padding-right:8px;color:#858585;user-select:none}
    .pipe{color:#3a3a3a;padding-right:8px}
    .code{color:#d4d4d4}
    .cm{color:#6a9955}.kw{color:#c586c0}.st{color:#ce9178}.nm{color:#b5cea8}.gd{color:#3a3a3a}
  </style></head><body>
  <div class="tabbar"><span class="tab">${esc(fname)}</span><span class="tabx">×</span></div>
  <div class="rule">────────────────────────────────────────</div>
  ${body}
  </body></html>`;
}

(async () => {
  const browser = await puppeteer.launch({
    executablePath: EXE, headless: 'new',
    args: ['--force-device-scale-factor=1.5'],
    defaultViewport: { width: 780, height: 400 },
  });
  const page = await browser.newPage();
  const dims = {};
  for (const r of renders) {
    const out = path.join('code_imgs', r.key + '.png');
    if (!fs.existsSync(out)) {
      await page.setContent(html(r.fname, r.code), { waitUntil: 'load' });
      const el = await page.$('body');
      const box = await el.boundingBox();
      await el.screenshot({ path: out });
      dims[r.key] = { w: Math.ceil(box.width), h: Math.ceil(box.height) };
    }
  }
  // measure missing dims
  for (const r of renders) {
    if (!dims[r.key]) {
      await page.setContent(html(r.fname, r.code), { waitUntil: 'load' });
      const box = await (await page.$('body')).boundingBox();
      dims[r.key] = { w: Math.ceil(box.width), h: Math.ceil(box.height) };
    }
  }
  fs.writeFileSync('code_dims.json', JSON.stringify(dims));
  await browser.close();
  console.log('rendered', renders.length, 'images');
})();
