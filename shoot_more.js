// capture extra evidence screenshots from the real running apps
const puppeteer = require('puppeteer-core');
const fs = require('fs');
const path = require('path');
const http = require('http');

const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.png': 'image/png', '.json': 'application/json', '.css': 'text/css' };
const server = http.createServer((req, res) => {
  let p = decodeURIComponent(req.url.split('?')[0]);
  if (p === '/') p = '/salla-app.html';
  const f = path.join(__dirname, p);
  if (!f.startsWith(__dirname) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); return res.end('nf'); }
  res.writeHead(200, { 'Content-Type': (MIME[path.extname(f)] || 'application/octet-stream') + '; charset=utf-8' });
  fs.createReadStream(f).pipe(res);
});
const EXE = [
  process.env.CHROME_PATH,
  'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
  'C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe',
  'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe',
  'C:\\Program Files\\Microsoft\\Edge\\Application\\msedge.exe',
].filter(Boolean).find(p => fs.existsSync(p));
if (!EXE) { console.error('NO CHROMIUM'); process.exit(1); }

const OUT = path.join(__dirname, 'evidence');
fs.mkdirSync(OUT, { recursive: true });
const shot = async (page, name) => { await page.screenshot({ path: path.join(OUT, name) }); console.log('shot:', name); };
const sleep = ms => new Promise(r => setTimeout(r, ms));
const tryClick = async (page, sel) => { try { await page.click(sel, { timeout: 1200 }); await sleep(500); return true; } catch { return false; } };
const tryType = async (page, sel, txt) => { try { await page.type(sel, txt, { delay: 20 }); return true; } catch { return false; } };

const FORGED_USER = {
  v: 1, logged: true, setupDone: true, setupRole: 'user', mode: 'user', seq: 0,
  user: { name: 'مختبر الاختراق', phone: '01000000000', gov: 'القاهرة', center: 'مدينة نصر', cardNo: '9999', courier: null, cdraft: { vehicle: 'دراجة', p: 0, id: 0, l: 0 } },
  avail: 5000, pending: 0, reserved: 0, used: 0, held: {},
  orders: [], redemptions: [], tx: [], notes: [], pkgs: [], ratings: [], stores: [],
  cart: { sid: null, q: {}, bal: null, br: 0 },
  mk: { gov: '', center: '' }, pk: { gov: '', center: '' }, storeQ: '',
  draft: null, otp: ''
};

(async () => {
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  const BASE = `http://127.0.0.1:${server.address().port}`;
  const browser = await puppeteer.launch({
    executablePath: EXE, headless: 'new',
    args: ['--lang=ar', '--window-size=430,900', '--force-device-scale-factor=1'],
    defaultViewport: { width: 430, height: 900 },
  });

  /* ===== customer app — forged session, walk every screen ===== */
  let ctx = await browser.createBrowserContext();
  let page = await ctx.newPage();
  await page.evaluateOnNewDocument(u => localStorage.setItem('salla-app-v2', JSON.stringify(u)), FORGED_USER);
  await page.goto(BASE + '/salla-app.html', { waitUntil: 'networkidle0' });
  await sleep(1800);

  await tryClick(page, '[data-a="tab"][data-to="card"]'); await shot(page, '10-user-wallet-card.png');
  await tryClick(page, '[data-a="buyPlan"]') || await tryClick(page, '[data-a="buyPkg"]') || await tryClick(page, '[data-a="buyDaily"]');
  await sleep(600); await shot(page, '11-user-plan-purchase.png');

  await tryClick(page, '[data-a="tab"][data-to="orders"]'); await shot(page, '12-user-orders.png');
  await tryClick(page, '[data-a="startOrder"]'); await sleep(500); await shot(page, '13-user-order-start.png');

  await tryClick(page, '[data-a="tab"][data-to="market"]'); await sleep(400);
  await tryClick(page, '[data-a="addTo"]'); await sleep(500); await shot(page, '14-user-cart-add.png');
  await tryClick(page, '[data-a="makeQR"]'); await sleep(600); await shot(page, '15-user-qr-redemption.png');

  await tryClick(page, '[data-a="tab"][data-to="account"]'); await shot(page, '16-user-account.png');
  await tryClick(page, '[data-a="saveProfile"]'); await sleep(400); await shot(page, '17-user-profile.png');
  await tryClick(page, '[data-a="pickRole"]'); await sleep(500); await shot(page, '18-user-courier-mode.png');
  await ctx.close();

  /* otp brute force attempt — wrong codes */
  ctx = await browser.createBrowserContext();
  page = await ctx.newPage();
  await page.goto(BASE + '/salla-app.html', { waitUntil: 'networkidle0' });
  await sleep(1600);
  await tryType(page, '#ph', '01055556666');
  await tryClick(page, '[data-a="sendOtp"]'); await sleep(600);
  const otps = await page.$$('.otp-i');
  if (otps.length) {
    for (let i = 0; i < Math.min(6, otps.length); i++) await otps[i].type('0');
    await tryClick(page, '[data-a="verifyOtp"]'); await sleep(700);
  }
  await shot(page, '19-user-otp-wrong-attempt.png');
  await ctx.close();

  /* ===== merchant app — real login then every tab ===== */
  ctx = await browser.createBrowserContext();
  page = await ctx.newPage();
  await page.goto(BASE + '/salla-merchant-app.html', { waitUntil: 'networkidle0' });
  await sleep(1600);
  await tryClick(page, '[data-a="forgot"]'); await sleep(500); await shot(page, '20-merchant-forgot.png');
  await page.goto(BASE + '/salla-merchant-app.html', { waitUntil: 'networkidle0' });
  await sleep(1200);
  await tryType(page, '[data-in="lu"]', 'nakheel');
  await tryType(page, '[data-in="lp"]', '12345678');
  await tryClick(page, '[data-a="login"]'); await sleep(1400);
  await shot(page, '21-merchant-dashboard.png');

  await tryClick(page, '[data-a="tab"][data-to="scan"]'); await shot(page, '22-merchant-scan-qr.png');
  await tryType(page, 'input', 'RDM-0001').catch(()=>{});
  await tryClick(page, '[data-a="scanSubmit"]') || await tryClick(page, '[data-a="confirmRdm"]');
  await sleep(600); await shot(page, '23-merchant-redeem-confirm.png');

  await tryClick(page, '[data-a="tab"][data-to="history"]'); await shot(page, '24-merchant-history.png');
  await tryClick(page, '[data-a="openHist"]') || await tryClick(page, '[data-a="hStatus"]');
  await sleep(500); await shot(page, '25-merchant-history-detail.png');

  await tryClick(page, '[data-a="tab"][data-to="account"]'); await shot(page, '26-merchant-account.png');
  await tryClick(page, '[data-a="changePw"]'); await sleep(500); await shot(page, '27-merchant-changepw.png');
  await tryClick(page, '[data-a="saveBranch"]') || await tryClick(page, '[data-a="togBranch"]') || await tryClick(page, '[data-a="toggleBranch"]');
  await sleep(500); await shot(page, '28-merchant-branches.png');
  await tryClick(page, '[data-a="saveProduct"]') || await tryClick(page, '[data-a="pickProductImg"]') || await tryClick(page, '[data-a="toggleProduct"]');
  await sleep(500); await shot(page, '29-merchant-product-form.png');
  await ctx.close();

  await browser.close();
  server.close();
  console.log('DONE extra shots in', OUT);
})().catch(e => { console.error(e); process.exit(1); });
