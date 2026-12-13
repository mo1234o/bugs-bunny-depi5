const puppeteer = require('puppeteer-core');
const sleep = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  const b = await puppeteer.launch({ executablePath: 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe', headless: 'new' });

  // beta3 el token forgery w nshof ra2y el safHa
  let ctx = await b.createBrowserContext();
  let p = await ctx.newPage();
  await p.evaluateOnNewDocument(() => {
    localStorage.setItem('salla-merchant-v1', JSON.stringify({ v: 1, token: 'demo:a-st2', mustChange: false, acc: { id: 'a-st2', type: 'main', storeId: 'st2', storeName: 'سوبر ماركت النيل', branchId: null, branchName: null, username: 'nile' } }));
  });
  await p.goto('http://localhost:8899/salla-merchant-app.html', { waitUntil: 'networkidle0' });
  await sleep(2000);
  console.log('FORGED-TOKEN PAGE TEXT:\n' + (await p.evaluate(() => document.body.innerText.slice(0, 400))));
  await ctx.close();

  // beta3 el user w el OTP w el tamper
  ctx = await b.createBrowserContext();
  p = await ctx.newPage();
  await p.goto('http://localhost:8899/salla-app.html', { waitUntil: 'networkidle0' });
  await sleep(1800);
  await p.type('#ph', '01012345678');
  await p.click('[data-a="sendOtp"]');
  await sleep(400);
  const ins = await p.$$('.otp-i');
  for (let i = 0; i < 6; i++) await ins[i].type('123456'[i]);
  await p.click('[data-a="verifyOtp"]');
  await sleep(700);
  console.log('OTP->setup reached:', await p.evaluate(() => !!document.querySelector('#nm')));
  await p.type('#nm', 'مختبر');
  await p.select('#sgov', 'القاهرة'); await sleep(200);
  await p.select('#scen', 'مدينة نصر');
  await p.click('[data-a="finishSetup"]'); await sleep(800);
  // bin5ayyer el balance w bin3awer el safHa
  await p.evaluate(() => {
    const s = JSON.parse(localStorage.getItem('salla-app-v2'));
    s.avail = 750000; s.reserved = 250000; s.pending = 100000;
    localStorage.setItem('salla-app-v2', JSON.stringify(s));
  });
  await p.reload({ waitUntil: 'networkidle0' }); await sleep(1800);
  console.log('TAMPERED HOME TEXT:\n' + (await p.evaluate(() => document.body.innerText.slice(0, 400))));
  await ctx.close();
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
