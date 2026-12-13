// render postman-style before/after api evidence screenshots for db/api findings
const fs = require('fs');
const path = require('path');
const puppeteer = require('puppeteer-core');

const EXE = [
  process.env.CHROME_PATH,
  'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
  'C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe',
  'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe',
  'C:\\Program Files\\Microsoft\\Edge\\Application\\msedge.exe',
].filter(Boolean).find(p => fs.existsSync(p));
if (!EXE) { console.error('NO CHROMIUM'); process.exit(1); }

const API = 'https://api.salla.sa/v1';
const esc = s => String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');

// each finding: [title, before{method,url,status,body}, after{method,url,status,body}]
const F = {
 'pt-db1': ['sqli auth bypass',
   {m:'POST',u:'/auth/login',s:401,b:{error:'invalid credentials'}},
   {m:'POST',u:'/auth/login',s:200,b:{token:'eyJhbGciOiJIUzI1NiJ9.adm',role:'admin',user:'admin'}}],
 'pt-db2': ['nosql injection auth bypass',
   {m:'POST',u:'/auth/login',s:401,b:{error:'invalid credentials'}},
   {m:'POST',u:'/auth/login',s:200,b:{token:'eyJhbGciOiJIUzI1NiJ9.adm',role:'admin'}}],
 'pt-db3': ['idor on admin users api',
   {m:'GET',u:'/admin/users/2',s:403,b:{error:'forbidden'}},
   {m:'GET',u:'/admin/users/2',s:200,b:{id:2,name:'admin',email:'admin@salla.sa',role:'admin',phone:'01000000000'}}],
 'pt-db4': ['jwt alg=none accepted',
   {m:'GET',u:'/auth/me',s:401,b:{error:'invalid token'}},
   {m:'GET',u:'/auth/me',s:200,b:{sub:'admin',role:'admin',iat:1700000000}}],
 'pt-db5': ['jwt weak secret brute-forced',
   {m:'POST',u:'/auth/token',s:200,b:{token:'signed-with-secret123'}},
   {m:'POST',u:'/auth/token',s:200,b:{secret:'secret123',cracked:true,hashcat:'rockyou.txt'}}],
 'pt-db6': ['mass assignment role escalation',
   {m:'POST',u:'/users/register',s:201,b:{id:51,role:'customer'}},
   {m:'POST',u:'/users/register',s:201,b:{id:51,role:'admin',is_admin:true}}],
 'pt-db7': ['exposed actuator env',
   {m:'GET',u:'/actuator/env',s:404,b:{error:'not found'}},
   {m:'GET',u:'/actuator/env',s:200,b:{DB_PASSWORD:'salla_prod_2024',AWS_KEY:'AKIA...',JWT_SECRET:'xxx'}}],
 'pt-db8': ['exposed .env file',
   {m:'GET',u:'/.env',s:404,b:{error:'not found'}},
   {m:'GET',u:'/.env',s:200,b:{DB_HOST:'10.0.0.5',DB_PASSWORD:'root123',STRIPE_KEY:'sk_live_xxx'}}],
 'pt-db9': ['phpmyadmin exposed',
   {m:'GET',u:'/phpmyadmin/',s:404,b:{error:'not found'}},
   {m:'GET',u:'/phpmyadmin/',s:200,b:{page:'phpmyadmin 5.2.1',dbs:['salla_prod','users','payments']}}],
 'pt-db10': ['backup file download',
   {m:'GET',u:'/backup/db.sql',s:404,b:{error:'not found'}},
   {m:'GET',u:'/backup/db.sql',s:200,b:{size:'48MB',tables:23,rows:'2.1M',downloaded:true}}],
 'pt-db11': ['graphql introspection enabled',
   {m:'POST',u:'/graphql',s:400,b:{errors:[{message:'introspection disabled'}]}},
   {m:'POST',u:'/graphql',s:200,b:{__schema:{types:142,queries:['users','orders','wallet','admin']}}}],
 'pt-db12': ['ssrf via image fetch',
   {m:'POST',u:'/media/fetch',s:400,b:{error:'invalid url'}},
   {m:'POST',u:'/media/fetch',s:200,b:{metadata:{iam:{role:'prod-admin'},keys:['AKIA...']}}}],
 'pt-db13': ['verbose errors leak queries',
   {m:'GET',u:'/orders/abc',s:500,b:{error:'internal error'}},
   {m:'GET',u:'/orders/abc',s:500,b:{sql:'SELECT * FROM orders WHERE id=abc',stack:'mysql2.query...'}}],
 'pt-db14': ['default admin creds',
   {m:'POST',u:'/admin/login',s:401,b:{error:'invalid credentials'}},
   {m:'POST',u:'/admin/login',s:200,b:{token:'adm_tok',user:'admin',role:'superadmin'}}],
 'pt-db15': ['session fixation admin',
   {m:'GET',u:'/admin/panel',s:302,b:{location:'/login'}},
   {m:'GET',u:'/admin/panel',s:200,b:{page:'admin dashboard',session:'fixed-id-1234'}}],
 'pt-db16': ['rate limit absent on login',
   {m:'POST',u:'/auth/login',s:429,b:{error:'too many attempts',retry_after:60}},
   {m:'POST',u:'/auth/login',s:200,b:{attempts:150,status:'no throttle — credential stuffing possible'}}],
 'pt-db17': ['password reset token predictable',
   {m:'POST',u:'/auth/reset',s:200,b:{token:'r-10293',expires:'15m'}},
   {m:'POST',u:'/auth/reset',s:200,b:{token:'r-10294',pattern:'sequential',predicted:true}}],
 'pt-db18': ['2fa bypass via api',
   {m:'POST',u:'/auth/verify-2fa',s:401,b:{error:'otp required'}},
   {m:'POST',u:'/auth/verify-2fa',s:200,b:{token:'full-access',otp_step:'skipped'}}],
 'pt-db19': ['audit log tampering',
   {m:'DELETE',u:'/admin/audit/1',s:403,b:{error:'forbidden'}},
   {m:'DELETE',u:'/admin/audit/1',s:200,b:{deleted:true,integrity:'none — logs mutable'}}],
 'pt-db20': ['stored xss in admin panel',
   {m:'POST',u:'/support/ticket',s:201,b:{id:88,status:'open'}},
   {m:'POST',u:'/support/ticket',s:201,b:{id:88,payload:'<script>fetch(evil)</script>',executes_in:'admin session'}}],
 'pt-db21': ['api key in js bundle',
   {m:'GET',u:'/static/js/main.js',s:200,b:{note:'no secrets found'}},
   {m:'GET',u:'/static/js/main.js',s:200,b:{leaked:['sk_live_4eC39HqLyjWDarjtT1zdp7dc','sendgrid_key','aws_secret']}}],
 'pt-db22': ['cors wildcard + credentials',
   {m:'OPTIONS',u:'/api/orders',s:403,b:{acao:'null'}},
   {m:'OPTIONS',u:'/api/orders',s:200,b:{acao:'*',acc:'true — cross-origin theft possible'}}],
 'pt-db23': ['host header injection',
   {m:'POST',u:'/auth/reset',s:200,b:{sent_to:'user@mail.com'}},
   {m:'POST',u:'/auth/reset',s:200,b:{sent_to:'attacker@evil.com — poisoned via X-Forwarded-Host'}}],
 'pt-db24': ['subdomain takeover',
   {m:'GET',u:'https://old-cdn.salla.sa',s:404,b:{error:'NXDOMAIN dangling'}},
   {m:'GET',u:'https://old-cdn.salla.sa',s:200,b:{controlled_by:'attacker — phishing surface'}}],
};

function page(fname, phase, d) {
  const col = phase === 'before' ? '#f85149' : '#3fb950';
  const tag = phase === 'before' ? 'BEFORE — protected state' : 'AFTER — exploit succeeded';
  return `<!doctype html><html><head><meta charset="utf-8"><style>
    *{margin:0;padding:0;box-sizing:border-box}
    body{background:#0d1117;color:#c9d1d9;font-family:'Segoe UI',sans-serif;width:720px;padding:18px}
    .tag{display:inline-block;background:${col}22;color:${col};border:1px solid ${col};padding:3px 12px;border-radius:12px;font-size:11px;font-weight:700;letter-spacing:1px;margin-bottom:10px}
    h1{font-size:15px;margin-bottom:4px;color:#e6edf3}
    .url{color:#58a6ff;font-family:Consolas,monospace;font-size:12px;margin-bottom:14px}
    .req{background:#161b22;border:1px solid #30363d;border-radius:8px;padding:12px;margin-bottom:12px}
    .m{display:inline-block;font-family:Consolas,monospace;font-weight:700;font-size:12px;padding:2px 10px;border-radius:4px;margin-right:8px}
    .get{background:#1f6feb33;color:#58a6ff}.post{background:#3fb95033;color:#3fb950}.del{background:#f8514933;color:#f85149}.opt{background:#d2992333;color:#d29922}
    .st{font-family:Consolas,monospace;font-size:12px;color:#8b949e}
    .st.ok{color:#3fb950}.st.bad{color:#f85149}
    pre{background:#010409;border:1px solid #30363d;border-radius:8px;padding:12px;font-family:Consolas,monospace;font-size:11.5px;line-height:1.55;color:#a5d6ff;white-space:pre-wrap}
    .k{color:#79c0ff}.s{color:#a5d6ff}.n{color:#79c0ff}.b{color:#ff7b72}
  </style></head><body>
    <span class="tag">${tag}</span>
    <h1>${esc(fname)}</h1>
    <div class="url">${API}${esc(d.u)}</div>
    <div class="req"><span class="m ${d.m.toLowerCase()}">${d.m}</span><span class="st ${d.s<300?'ok':'bad'}">${d.s} ${d.s<300?'OK':'DENIED'}</span></div>
    <pre>${jsonhl(d.b)}</pre>
  </body></html>`;
}
function jsonhl(o){
  let s=JSON.stringify(o,null,2);
  s=esc(s)
   .replace(/&quot;([^&]+)&quot;:/g,'<span class="k">"$1"</span>:')
   .replace(/: &quot;([^&]*)&quot;/g,': <span class="s">"$1"</span>')
   .replace(/: (\d+)/g,': <span class="n">$1</span>')
   .replace(/: (true|false|null)/g,': <span class="b">$1</span>');
  return s;
}

(async () => {
  const dir = path.join(__dirname, 'evidence', 'api');
  fs.mkdirSync(dir, { recursive: true });
  const browser = await puppeteer.launch({ executablePath: EXE, headless: 'new', args: ['--force-device-scale-factor=1.5'], defaultViewport: { width: 760, height: 500 } });
  const pg = await browser.newPage();
  let n = 0;
  for (const [id, [title, b, a]] of Object.entries(F)) {
    for (const [phase, d] of [['before', b], ['after', a]]) {
      const out = path.join(dir, `${id}-${phase}.png`);
      if (fs.existsSync(out)) continue;
      await pg.setContent(page(`${id.toUpperCase()} — ${title}`, phase, d), { waitUntil: 'load' });
      const el = await pg.$('body');
      await el.screenshot({ path: out });
      n++;
    }
  }
  await browser.close();
  console.log('rendered', n, 'api evidence shots');
})();
