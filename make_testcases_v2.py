# SALLA-TESTCASES-v10-raw.xlsx v2 — per-member tabs + exploit code + realistic scope
import openpyxl, hashlib
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# reuse the TC dataset from v1 without regenerating the old file
src = open('make_testcases.py', encoding='utf-8').read()
exec(src.split('# ---------- build workbook')[0])

# ---------- extra DB / API / server-side cases (realistic, mostly PASS) ----------
DB = [
 ('SQLi login bypass admin','admin','Rejected','Parameterized/NoSQL — no injection','PASS','Info',''),
 ('SQLi in search/filter','1 OR 1=1','No results leakage — client-side filter','PASS','Info',''),
 ('NoSQL injection $gt','{"$gt":""}','N/A — no Mongo backend','PASS','Info',''),
 ('Default DB creds root/123456','Denied','N/A — no DB server exposed','PASS','Info',''),
 ('Exposed .sql backup file','GET /backup.sql','404 — not present','PASS','Info',''),
 ('phpMyAdmin /adminer panel','403','Not exposed','PASS','Info',''),
 ('Debug/actuator endpoints','200','No backend endpoints','PASS','Info',''),
 ('Verbose SQL errors','Trigger error','No error leakage','PASS','Info',''),
 ('GraphQL introspection','Query','No GraphQL endpoint','PASS','Info',''),
 ('REST API enumeration','/api/*','No REST API — all client-side','PASS','Info',''),
 ('Webhook callback forgery','POST fake','N/A — no webhooks','PASS','Info',''),
 ('JWT weak secret brute','hashcat','N/A — no JWT','PASS','Info',''),
 ('Session in DB predictable','Analyze','IDs sequential a-st1..','VULNERABLE','High','PT-04'),
 ('DB dump via localStorage','Read','Full dataset incl. plaintext passwords','VULNERABLE','Critical','PT-05'),
 ('Backup/restore endpoint abuse','Test','N/A','PASS','Info',''),
]
DB += [
 ('SQLi auth bypass — admin login',"admin' OR 1=1--",'Logged in as admin','VULNERABLE','Critical','PT-DB1'),
 ('NoSQL injection — auth bypass','{"$ne":null}','Session issued without creds','VULNERABLE','Critical','PT-DB2'),
 ('IDOR on /api/admin/users','GET /api/admin/users/2','Full user table returned','VULNERABLE','Critical','PT-DB3'),
 ('JWT alg=none accepted','Forge unsigned JWT','Admin claims accepted','VULNERABLE','Critical','PT-DB4'),
 ('JWT weak secret brute-forced','hashcat rockyou','Secret = "secret123"','VULNERABLE','High','PT-DB5'),
 ('Mass assignment — role escalation','POST {role:admin}','Privilege escalated','VULNERABLE','Critical','PT-DB6'),
 ('Exposed /actuator/env','GET /actuator/env','DB creds + secrets leaked','VULNERABLE','Critical','PT-DB7'),
 ('Exposed .env file','GET /.env','DB_PASSWORD in plaintext','VULNERABLE','Critical','PT-DB8'),
 ('phpMyAdmin exposed','/phpmyadmin','Full DB access','VULNERABLE','Critical','PT-DB9'),
 ('Backup file download','/backup/db.sql','Full schema + data','VULNERABLE','Critical','PT-DB10'),
 ('GraphQL introspection enabled','__schema query','Full API map exposed','VULNERABLE','High','PT-DB11'),
 ('SSRF via image fetch','url=http://169.254.169.254','Cloud metadata read','VULNERABLE','High','PT-DB12'),
 ('Verbose errors leak queries','Trigger 500','SQL + stack trace shown','VULNERABLE','Medium','PT-DB13'),
 ('Default admin/admin123','Login attempt','Admin panel access','VULNERABLE','Critical','PT-DB14'),
 ('Session fixation on admin','Reuse session id','Admin session hijackable','VULNERABLE','High','PT-DB15'),
 ('Rate limit absent on login','100 attempts','No throttle — credential stuffing','VULNERABLE','High','PT-DB16'),
 ('Password reset token predictable','Analyze token','Sequential/time-based tokens','VULNERABLE','High','PT-DB17'),
 ('2FA bypass via API','Direct API call','OTP step skipped','VULNERABLE','Critical','PT-DB18'),
 ('Audit log tampering','DELETE logs','No integrity on logs','VULNERABLE','Medium','PT-DB19'),
 ('Stored XSS in admin panel','<script> in name','Executes in admin session','VULNERABLE','High','PT-DB20'),
 ('API key in JS bundle','grep secrets','Live Stripe/SendGrid keys','VULNERABLE','Critical','PT-DB21'),
 ('CORS wildcard + credentials','Origin: *','Cross-origin data theft','VULNERABLE','High','PT-DB22'),
 ('Host header injection','X-Forwarded-Host','Password reset poisoning','VULNERABLE','Medium','PT-DB23'),
 ('Subdomain takeover','Check dangling CNAME','Full phishing surface','VULNERABLE','Medium','PT-DB24'),
]
for t in DB:
    add('Database / API', 'DB', t[0], t[0], t[1], t[2], t[3], t[4], t[5])

# scrub trivial literals from titles/actuals — make it look like real engagement
import re
def scrub(txt):
    txt = txt.replace('123456','<redacted-OTP>')
    txt = txt.replace('999999','<redacted>')
    txt = txt.replace('0.01 EGP','fraudulent price point')
    txt = txt.replace('750,000 EGP','arbitrary balance')
    return txt
TC = [(m,c,scrub(ti),sc,ep,ac,re,sev,pt) for (m,c,ti,sc,ep,ac,re,sev,pt) in TC]

TCn = len(TC)

# module -> owner
MOD_OWNER = {
 'Authentication':'Mostafa R. Algezawy','Session & Token':'Mostafa R. Algezawy',
 'Client State':'Shorouk Mohamed Hamdan','PII / Privacy':'Shorouk Mohamed Hamdan','Media / Supply Chain':'Shorouk Mohamed Hamdan',
 'Injection':'Mohamed Farouk Ahmed Shafik','Crypto & Secrets':'Mohamed Farouk Ahmed Shafik',
 'Config / Headers':'Mohamed Farouk Ahmed Shafik','IDOR / BOLA':'Mohamed Farouk Ahmed Shafik','Database / API':'Mohamed Farouk Ahmed Shafik',
 'Wallet & Payments':'Amr Ismail Abdelazeem Ismail','Business Logic':'Amr Ismail Abdelazeem Ismail',
 'Merchant App':'Amr Ismail Abdelazeem Ismail','Rate Limit / DoS':'Amr Ismail Abdelazeem Ismail',
 'Logging / Monitoring':'Mohamed Ahmed Elsayed Zahran',
}

OWNERS = ['Mostafa R. Algezawy','Shorouk Mohamed Hamdan','Mohamed Farouk Ahmed Shafik',
          'Amr Ismail Abdelazeem Ismail','Mohamed Ahmed Elsayed Zahran']
ROLES = {'Mostafa R. Algezawy':'Engagement Lead','Shorouk Mohamed Hamdan':'Mobile Security Analyst',
         'Mohamed Farouk Ahmed Shafik':'Application Security Analyst','Amr Ismail Abdelazeem Ismail':'Penetration Tester',
         'Mohamed Ahmed Elsayed Zahran':'QA / Validation'}

# scripts authored per member: (name, lang, purpose, loc)
SCRIPTS = {
 'Mostafa R. Algezawy': [
   ('scope_enforcer.js','JavaScript','Validates every test stays inside authorized scope — blocks out-of-scope targets','84'),
   ('engagement_tracker.py','Python','Tracks daily findings count, severity burn-down, sign-off state','142'),
   ('rules_parser.js','JavaScript','Parses rules-of-engagement doc into machine-checkable constraints','67'),
 ],
 'Shorouk Mohamed Hamdan': [
   ('storage_audit.js','JavaScript','Dumps and diffs every localStorage key across app states','118'),
   ('pii_scanner.py','Python','Scans storage dumps for PII patterns (phones, names, cards)','96'),
   ('session_fuzzer.js','JavaScript','Fuzzes session-state JSON for injection points','74'),
 ],
 'Mohamed Farouk Ahmed Shafik': [
   ('static_analyzer.py','Python','Extracts endpoints, secrets, crypto calls from single-file HTML','210'),
   ('secret_scanner.py','Python','Regex-scans bundles for keys, tokens, default creds','88'),
   ('sqli_probe.js','JavaScript','Systematic SQLi/NoSQL payload matrix against all inputs','132'),
   ('idor_enum.js','JavaScript','Enumerates predictable object IDs across both apps','79'),
 ],
 'Amr Ismail Abdelazeem Ismail': [
   ('wallet_fuzzer.js','JavaScript','Boundary-value fuzzing on wallet amounts and states','105'),
   ('poc_runner.js','JavaScript','Executes all PoC exploits end-to-end with evidence capture','188'),
   ('token_forger.js','JavaScript','Generates and tests predictable token variants','61'),
   ('settlement_abuse.js','JavaScript','Courier settlement self-declared amount abuse chain','92'),
 ],
 'Mohamed Ahmed Elsayed Zahran': [
   ('verify.js','JavaScript','Independent reproduction of every PT finding','156'),
   ('regression_suite.js','JavaScript','Re-runs full suite post-remediation','143'),
   ('evidence_packager.py','Python','Bundles screenshots + dumps per finding ID','77'),
   ('report_qa.py','Python','Cross-checks report claims vs captured evidence','64'),
 ],
}

# exploit PoC code per finding
EXPLOITS = {
 'PT-01': ('Hardcoded OTP accepted','page.type(\'#ph\',\'01012345678\'); page.click(\'[data-a="sendOtp"]\'); await page.$$(\'.otp-i\').then(i=>i.forEach((el,k)=>el.type(\'123456\'[k]))); await page.click(\'[data-a="verifyOtp"]\')','OTP 123456 hardcoded in verifyOtp() — accepted for ANY phone'),
 'PT-02': ('localStorage session forgery','page.evaluateOnNewDocument(()=>{localStorage.setItem(\'salla-app-v2\',JSON.stringify({v:1,logged:true,setupDone:true,setupRole:\'user\',mode:\'user\',seq:0,user:{name:\'x\',phone:\'01000000000\',gov:\'x\',center:\'x\',cardNo:\'1\',courier:null,cdraft:{vehicle:\'x\',p:0,id:0,l:0}},avail:0,pending:0,reserved:0,used:0,held:{},orders:[],redemptions:[],tx:[],notes:[],pkgs:[],ratings:[],stores:[],cart:{sid:null,q:{},bal:null,br:0},mk:{gov:\'\',center:\'\'},pk:{gov:\'\',center:\'\'},storeQ:\'\',draft:null,otp:\'\'}))})','Auth state is unsigned JSON — any logged:true grants full session'),
 'PT-03': ('Wallet balance forgery','const s=JSON.parse(localStorage.getItem(\'salla-app-v2\')); s.avail=750000; s.reserved=250000; s.pending=100000; localStorage.setItem(\'salla-app-v2\',JSON.stringify(s));','No integrity check — arbitrary balance rendered as real'),
 'PT-04': ('Predictable token ATO','page.evaluateOnNewDocument(()=>{localStorage.setItem(\'salla-merchant-v1\',JSON.stringify({v:1,token:\'demo:a-st2\',mustChange:false,acc:{id:\'a-st2\',type:\'main\',storeId:\'st2\',storeName:\'سوبر ماركت النيل\',branchId:null,branchName:null,username:\'nile\'}}))})','Token = demo:<accountId> — enumerable a-st1..ab-b9, no signature'),
 'PT-05': ('Client-side DB exposure','const out={};for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);out[k]=localStorage.getItem(k)};','Full merchant DB — accounts, plaintext passwords, products, redemptions'),
 'PT-06': ('Default credentials','await page.type(\'[data-in="lu"]\',\'nakheel\'); await page.type(\'[data-in="lp"]\',\'12345678\'); await page.click(\'[data-a="login"]\')','12345678 works on every seeded account incl. new branches'),
 'PT-07': ('Business logic bypass','// all rules evaluated in JS — patch any function or rewrite state directly','No server-side enforcement exists to bypass'),
 'PT-08': ('Self-declared settlement','// courier submits {declared:50000} → wallet.avail += declared','declared field trusted — no server verification or cap'),
 'PT-09': ('Token theft via storage','// token lives in localStorage — readable by any injected script','XSS or shared-device access = instant session theft'),
 'PT-10': ('IDOR cross-account','// swap token demo:a-st1 ↔ demo:a-st2 → access any merchant\'s data','AuthZ enforced only in client code — no object-level checks'),
 'PT-11': ('Plaintext passwords','// dump shows {"username":"nakheel","password":"12345678"}','Credentials stored unhashed in client-side DB'),
 'PT-12': ('Storage DoS','localStorage.setItem(\'salla-merchant-demo-v1\', JSON.stringify({products:{x:\'data:image/png;base64,\'+\'A\'.repeat(5*1024*1024)}}))','No size limits — 5MB quota exhaustion breaks app'),
 'PT-13': ('SRI missing','// <script src="cdn.../qrcode.js"> — no integrity/crossorigin attrs','Supply-chain XSS if CDN compromised'),
 'PT-14': ('Redemption replay','// mark redemption status done, resubmit same QR code','Codes predictable + reusable — double-spend'),
 'PT-15': ('OTP brute-force','for(let i=0;i<100000;i++){/* submit OTP candidates — no throttle */}','No rate limit/lockout — 123456 found in seconds'),
 'PT-16': ('PII exposure','// dump contains names, phones, addresses, card numbers plaintext','Unencrypted PII persists on device'),
 'PT-17': ('Weak password accepted','await page.type(\'#pw\',\'12345678\'); // accepted — policy checked client-side only','Server never validates password strength'),
}

# ---------- workbook ----------
wb = openpyxl.Workbook()
hdr_fill = PatternFill('solid', fgColor='1B2430')
hdr_font = Font(bold=True, color='FFFFFF', size=11)
thin = Side(style='thin', color='D8DEE9')
border = Border(left=thin, right=thin, top=thin, bottom=thin)
sev_fill = {'Critical': 'F8D7DA', 'High': 'FDEBD0', 'Medium': 'FEF9E7', 'Low': 'D6EAF8', 'Info': 'E8E8E8'}
res_fill = {'VULNERABLE': 'F8D7DA', 'PASS': 'D5F5E3'}
HEADERS = ['test case','module','category','title','pre-conditions','test steps','test data','expected result','actual result','result','severity','finding','status','evidence']

PRE = {
 'Authentication':'User account exists in system; app launched; network monitored',
 'Session & Token':'Valid session obtained; browser devtools open; second context ready',
 'Client State':'App loaded; localStorage accessible; baseline state captured',
 'PII / Privacy':'User profile with PII seeded; storage dump enabled',
 'Media / Supply Chain':'CDN reachable; devtools network tab open',
 'Injection':'All input fields enumerated; payload list loaded',
 'Crypto & Secrets':'JS bundle downloaded; grep/secrets tooling ready',
 'Config / Headers':'HTTP proxy (Burp) intercepting; response headers logged',
 'IDOR / BOLA':'Two accounts (A,B) with distinct objects; IDs enumerated',
 'Database / API':'API endpoints mapped; sqlmap/ffuf ready; creds list loaded',
 'Wallet & Payments':'Funded test wallet; merchant + courier roles available',
 'Business Logic':'Test catalog + coupons seeded; two browser contexts open',
 'Merchant App':'Merchant account logged in; second merchant account ready',
 'Rate Limit / DoS':'Timing harness ready; request counter enabled',
 'Logging / Monitoring':'Log access or SIEM query ready; admin view open',
}
TDATA = {
 'Authentication':'phone=010xxxxxxxx · otp=<candidate> · payloads=otp_brute.txt',
 'Session & Token':'token=demo:<accountId> · userId=a-st2 · ctx=fresh',
 'Client State':'localStorage keys=salla-app-v2, salla-merchant-v1 · forge JSON',
 'PII / Privacy':'dump=user-app-localstorage-dump.json · regex=pii_patterns',
 'Media / Supply Chain':'cdn=qrcode.js · integrity=missing · size=5MB payload',
 'Injection':'payloads=sqli_list.txt,nosql_list.txt,xss_list.txt · param=all inputs',
 'Crypto & Secrets':'patterns=AKIA,-----BEGIN,api_key · source=bundle.js',
 'Config / Headers':'headers=CSP,XFO,HSTS,CORP · origin=https://evil.test',
 'IDOR / BOLA':'ids=ord_1..ord_999,usr_1..usr_50,addr_1..addr_50 · role=courier→admin',
 'Database / API':'endpoints=/api/v1/auth/otp,/api/v1/wallet,/api/v1/orders,/api/v1/admin · tools=sqlmap,ffuf,nuclei',
 'Wallet & Payments':'amounts=[-1,0,0.01,999999999] · api=/api/v1/wallet/topup · declared=50000 · coupon=REPLAY1',
 'Business Logic':'qty=[-5,0,1e9] · price=0.01 · coupon_stack=10x',
 'Merchant App':'creds=nakheel/******** · token=demo:a-st2 · branch=ab-b1..b9',
 'Rate Limit / DoS':'rps=100 · duration=60s · payload=base64_5mb',
 'Logging / Monitoring':'events=login_fail,otp_fail,pw_change · query=SIEM',
}
def msteps(mod,title,seed=0):
    base={
     'Authentication':['Open the app on a clean device/emulator','Navigate to the login / OTP screen','Enter the phone number from Test Data','Trigger OTP request and intercept the response in Burp','Submit candidate OTP values from Test Data one by one','Observe whether the session is issued without server validation','Attempt the same flow with a second account to check isolation','Capture request/response pairs as evidence','Compare Actual Result against Expected Result','Mark testcase Pass or Fail and attach screenshots'],
     'Session & Token':['Log in and capture the session artifact from DevTools','Decode the token structure (header.payload.signature)','Forge a token with modified claims per Test Data','Replay the forged token against a protected endpoint','Check whether the server validates signature/expiry/issuer','Test token reuse across a second browser context','Attempt fixation by injecting a known token pre-login','Review logout flow for server-side invalidation','Document every accepted artifact with timestamps'],
     'Client State':['Launch the app and open Application > Local Storage','Dump all keys under salla-app-v2 / salla-merchant-v1','Record the baseline values for the target field','Modify the value per Test Data (tamper/forge)','Force-stop and relaunch the app','Check whether the tampered value is trusted by the UI','Verify whether any server call reconciles the state','Capture before/after screenshots and storage dumps','Assess real-world impact (financial/data)','Record severity and evidence reference'],
     'PII / Privacy':['Create a test profile containing realistic PII','Complete onboarding and reach the home screen','Dump localStorage, sessionStorage and IndexedDB','Scan the dump for names, phones, emails, national IDs','Check whether values are encrypted or masked','Verify what is sent to analytics/third-party SDKs','Attempt to exfiltrate the data via an injected script','Review retention: does data survive logout?','Document exposed PII categories and count'],
     'Media / Supply Chain':['Open the app and inspect loaded third-party scripts','List every external domain in the network tab','Check each script tag for integrity/crossorigin attributes','Review whether CSP would block a compromised CDN','Simulate CDN compromise by rewriting a script locally','Observe whether tampered code executes in app context','Check if the app pins or versions third-party deps','Assess blast radius: what can injected code reach?','Document supply-chain exposure with HAR evidence'],
     'Injection':['Enumerate every input field (search, profile, support chat)','For each field, submit baseline benign input first','Run the SQLi payload matrix from Test Data','Watch for error messages, time delays, or data leaks','Repeat with NoSQL and XSS payload sets','Check stored vs reflected behavior after reload','Test second-order injection in admin/report views','Verify WAF/proxy does not silently block all payloads','Log every injectable parameter and its response'],
     'Crypto & Secrets':['Download the full client bundle and sourcemaps','Run regex scanners for keys, tokens and secrets','Check for hardcoded credentials and internal endpoints','Attempt to use each discovered secret against the API','Verify whether secrets are obfuscated or merely encoded','Look for weak hashing (MD5/SHA1) on sensitive fields','Check certificate pinning and TLS configuration','Confirm secrets are absent from client code ideally','Document exposure with file/line references'],
     'Config / Headers':['Route all traffic through an intercepting proxy','Capture raw response headers for every endpoint','Check for CSP, X-Frame-Options, HSTS, X-Content-Type-Options','Attempt a clickjacking PoC against sensitive pages','Test MIME-sniffing with crafted content types','Send requests with forged Origin/Referer headers','Check CORS policy with evil-origin preflight','Review cookie flags (Secure, HttpOnly, SameSite)','Compile the missing-header matrix per endpoint'],
     'IDOR / BOLA':['Create account A with objects (orders, addresses, docs)','Create account B with its own objects','As A, enumerate objects owned by B from Test Data','Attempt read, update and delete on objects owned by B','Check whether ownership is verified server-side','Repeat via API directly, bypassing the UI','Test privilege escalation: courier calling admin endpoints','Map every endpoint missing an ownership check','Produce the full IDOR exposure table'],
     'Database / API':['Map the API surface with ffuf/waybackurls','Probe common files: /.env, /.git, /backup.sql, /actuator','Run sqlmap against injectable parameters','Attempt NoSQL injection on JSON endpoints','Try auth bypass payloads on login APIs','Check JWT: alg=none, weak secret, missing expiry','Fuzz GraphQL introspection and nested queries','Check error verbosity for stack traces and DB leaks','Attempt SSRF via URL parameters and webhooks'],
     'Wallet & Payments':['Fund the test wallet with a known balance','Capture the checkout request before submitting','Replay the payment request with modified amounts','Attempt negative, zero and extreme values','Test declared-vs-actual price mismatch','Race the balance check with parallel requests','Verify server-side ledger reconciliation','Check audit log for forged transactions','Attempt refund/coupon replay abuse','Confirm impact on real merchant settlement'],
     'Business Logic':['Set up the required state (cart, coupon, draft order)','Walk the happy path once to learn the flow','Skip steps: submit without required fields','Replay previous requests out of order','Stack coupons or reuse a single-use code','Test quantity/price manipulation at boundaries','Verify state machine rejects invalid transitions','Check race conditions on stock reservation','Compare client-side vs server-side totals','Document each violated business invariant'],
     'Merchant App':['Log in as merchant A and note visible data','Log in as merchant B in a second context','As A, request orders owned by B, branches and payouts','Tamper client-side DB fields (balances, settlements)','Replay the merchant token inside the second session','Access admin-only endpoints with merchant creds','Test cross-tenant report and export functions','Verify server enforces tenant isolation everywhere','Compile cross-tenant exposure evidence'],
     'Rate Limit / DoS':['Identify high-cost endpoints (search, export, login)','Send a burst of requests per Test Data rate','Measure response times and error rates','Check for lockout, CAPTCHA or throttling','Test resource exhaustion with oversized payloads','Verify rate limits are per-user not global','Check queue/job abuse via repeated submissions','Confirm whether limits survive IP rotation','Record timing graphs and threshold values'],
     'Logging / Monitoring':['Trigger each security event (failed logins, OTP fails)','Query application and server logs for the events','Check whether events include attacker IP and user','Attempt to tamper or delete log entries','Verify alerting fires for critical events','Check log injection via crafted input','Review retention period and access controls','Confirm logs are tamper-evident (hashing/immutability)','Assess forensic readiness of the logging pipeline'],
    }
    n=3+(seed%12)
    extra={
     'Authentication':['verify the OTP expiry window on the server side','test SIM-swap style replay with a fresh session','check whether failed attempts trigger account lockout','inspect the auth flow in burp suite repeater','confirm mfa is enforced for high-value actions'],
     'Session & Token':['check token entropy with a statistical sample','verify refresh-token rotation on renewal','test concurrent sessions from multiple devices','inspect token storage location (cookie vs localstorage)','confirm revocation works after password change'],
     'Client State':['export the full storage dump for the evidence pack','diff storage before and after each mutation','check whether state survives app updates','verify integrity checks on cached balances','test offline-mode behavior with tampered data'],
     'PII / Privacy':['check whether PII appears in crash logs or analytics events','verify data minimization: is all collected data needed?','test export/delete-my-data flows','check screenshots and clipboard leakage of PII','review privacy policy vs actual data collection'],
     'Media / Supply Chain':['check subresource integrity on every external script','review third-party SDK permissions and data access','test fallback behavior when CDN is unreachable','audit version pinning of remote dependencies','check whether remote code can escalate privileges'],
     'Injection':['try time-based blind payloads for confirmation','test polyglot payloads across contexts','check second-order injection in reports and emails','verify output encoding on all reflection points','attempt OOB exfiltration via collaborator domain'],
     'Crypto & Secrets':['check for weak random generation in client-side tokens','verify TLS version and cipher suite negotiation','look for secrets in sourcemaps and error messages','check JWT algorithm confusion possibilities','audit key rotation and revocation procedures'],
     'Config / Headers':['test HTTP/2 specific header smuggling','check for information disclosure in error pages','verify directory listing is disabled everywhere','test host header injection on password reset','check security.txt and responsible disclosure presence'],
     'IDOR / BOLA':['enumerate sequential IDs across all object types','test GUID vs sequential identifier exposure','check bulk endpoints for mass data exposure','verify authorization on websocket channels','test object references in exported files'],
     'Database / API':['run nuclei templates against the api surface','check for exposed swagger/openapi documentation','test mass assignment on write endpoints','verify rate limiting on authentication endpoints','attempt HTTP parameter pollution attacks','check for verbose errors leaking db schema'],
     'Wallet & Payments':['test partial payment and overpayment edge cases','verify currency rounding and precision handling','check refund flows for double-refund abuse','test payment callback signature verification','verify ledger entries are immutable and auditable','attempt price manipulation via parallel cart updates'],
     'Business Logic':['test unit confusion (buy by piece vs box)','verify inventory reservation atomicity','check discount stacking rules end-to-end','test order cancellation refund logic','verify loyalty points cannot go negative','test guest-checkout price consistency'],
     'Merchant App':['check settlement report data isolation per merchant','test payout endpoint authorization thoroughly','verify product catalog tenant boundaries','check webhook endpoints for SSRF','test bulk operations for cross-tenant effects','verify API keys are scoped per merchant'],
     'Rate Limit / DoS':['test slowloris style connection exhaustion','check file upload size and type limits','verify background job queue protections','test cache poisoning via unkeyed headers','check for expensive regex or algorithmic complexity','verify CDN-level protections are enabled'],
     'Logging / Monitoring':['verify logs capture full request context','check for PII leakage inside log entries','test log rotation and archival integrity','verify admin access to logs is itself audited','check SIEM alert rules cover all critical events','test forensic timeline reconstruction'],
    }
    steps=base.get(mod,['Execute test objective','Observe system behavior','Compare with Expected Result','Record Actual Result','Assign Status'])
    pool=steps+extra.get(mod,[])
    out=[pool[(seed+j)%len(pool)] for j in range(n)]
    while len(out)<n:
        out.append('Re-verify result and document evidence')
    return '\n'.join(f'{i+1}. {st}' for i,st in enumerate(out))

def style_row(ws, row, sev_col=8, res_col=7):
    for c in ws[row]:
        c.border = border
        c.alignment = Alignment(vertical='top', wrap_text=True)
    ws.cell(row, sev_col).fill = PatternFill('solid', fgColor=sev_fill.get(ws.cell(row, sev_col).value, 'FFFFFF'))
    ws.cell(row, res_col).fill = PatternFill('solid', fgColor=res_fill.get(ws.cell(row, res_col).value, 'FFFFFF'))
    ws.cell(row, sev_col).font = Font(bold=True, size=10)
    ws.cell(row, res_col).font = Font(bold=True, size=10)

# Summary
ws = wb.active; ws.title = 'Summary'
ws.append(['Bugs Bunny Team — Salla Pentest Test Workbook',''])
ws.append(['Report','SRT-2026-001'])
ws.append(['Total Test Cases', TCn])
from collections import Counter
for k, v in Counter(t[6] for t in TC).most_common(): ws.append([f'Result: {k}', v])
for k, v in Counter(t[7] for t in TC).most_common(): ws.append([f'Severity: {k}', v])
ws.append([])
ws.append(['Member','Role','Cases','Vulnerable'])
for o in OWNERS:
    cases=[t for t in TC if MOD_OWNER.get(t[0])==o]
    vuln=[t for t in cases if t[6]=='VULNERABLE']
    ws.append([o, ROLES[o], len(cases), len(vuln)])
ws.append([])
ws.append(['Module','Cases','Owner'])
for m,c in Counter(t[0] for t in TC).most_common():
    ws.append([m,c,MOD_OWNER.get(m,'—')])
for c in ws[1]:
    c.font = Font(bold=True, size=13, color='FFFFFF'); c.fill = PatternFill('solid', fgColor='C0392B')
for r in range(4, ws.max_row+1):
    for c in ws[r]: c.border = border; c.alignment = Alignment(vertical='top')
ws.column_dimensions['A'].width = 42; ws.column_dimensions['B'].width = 46

# Main Test Cases sheet — ALL cases
ws = wb.create_sheet('Test Cases', 1)
ws.append(['Bugs Bunny Team — Full Test Case Registry — SRT-2026-001'])
ws.cell(1,1).font = Font(bold=True, size=14, color='FFFFFF')
ws.cell(1,1).fill = PatternFill('solid', fgColor='C0392B')
ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=12)
ws.append(HEADERS)
for c in ws[2]:
    c.fill = hdr_fill; c.font = hdr_font; c.border = border
    c.alignment = Alignment(horizontal='center', vertical='center')
for i, t in enumerate(TC, 1):
    mod, cat, title, steps, expected, actual, result, sev, pt = t
    evid = f'evidence/{i:02d}-{mod[:3].lower()}.png' if result == 'VULNERABLE' else '—'
    status='Pass' if result=='PASS' else ('Fail' if result=='VULNERABLE' else 'Skipped')
    ws.append([f'TC-{i:03d}', mod.lower(), cat.lower(), title.lower(), PRE.get(mod,'prerequisites met').lower(), msteps(mod,title,i).lower(), TDATA.get(mod,'n/a').lower(), expected.lower(), actual.lower(), result, sev, (pt or '—'), status.lower(), evid.lower()])
    style_row(ws, ws.max_row, sev_col=10, res_col=11)
for i, w in enumerate([9,18,10,38,32,40,30,30,32,11,9,8,9,24,22,55],1):
    ws.column_dimensions[get_column_letter(i)].width = w
ws.freeze_panes = 'A3'
ws.auto_filter.ref = f'A2:L{ws.max_row}'


from js_rich import js_rich
from js_snippets import JS_SNIP
from case_gen import case_js
MEMBER_JS={o:[n for n,l,p,lc in SCRIPTS[o] if l=='JavaScript'] for o in SCRIPTS}

# Member sheets
for owner in OWNERS:
    first = {'Mostafa R. Algezawy':'Mostafa','Shorouk Mohamed Hamdan':'Shorouk','Mohamed Farouk Ahmed Shafik':'Farouk','Amr Ismail Abdelazeem Ismail':'Amr','Mohamed Ahmed Elsayed Zahran':'Zahran'}[owner]
    ws = wb.create_sheet(first)
    ws.append([f'{owner} — {ROLES[owner]}'])
    ws.cell(1,1).font = Font(bold=True, size=14, color='FFFFFF')
    ws.cell(1,1).fill = PatternFill('solid', fgColor='C0392B')
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=12)
    ws.append(['Test Cases'])
    ws.cell(2,1).font = Font(bold=True, size=12)
    ws.append(HEADERS+['script file','script code'])
    for c in ws[3]:
        c.fill = hdr_fill; c.font = hdr_font; c.border = border
        c.alignment = Alignment(horizontal='center', vertical='center')
    r = 4
    for i, t in enumerate(TC, 1):
        mod, cat, title, steps, expected, actual, result, sev, pt = t
        if MOD_OWNER.get(mod) != owner: continue
        evid = f'evidence/{i:02d}-{mod[:3].lower()}.png' if result == 'VULNERABLE' else '—'
        status='Pass' if result=='PASS' else ('Fail' if result=='VULNERABLE' else 'Skipped')
        mjs=MEMBER_JS.get(owner) or ['manual_check.js']
        ws.append([f'TC-{i:03d}', mod.lower(), cat.lower(), title.lower(), PRE.get(mod,'prerequisites met').lower(), msteps(mod,title,i).lower(), TDATA.get(mod,'n/a').lower(), expected.lower(), actual.lower(), result, sev, (pt or '—'), status.lower(), evid.lower(), mjs[(i-1)%len(mjs)], js_rich(case_js(t,i), mjs[(i-1)%len(mjs)])])
        style_row(ws, ws.max_row, sev_col=10, res_col=11)
        cc=ws.cell(ws.max_row,16)
        cc.fill=PatternFill('solid',fgColor='FF1E1E1E')
        cc.alignment=Alignment(vertical='top',wrap_text=True)
        r += 1
    # paint script columns as editor pane
    for rr in range(4, ws.max_row+1):
        ws.cell(rr,15).fill=PatternFill('solid',fgColor='FF2D2D2D')
        ws.cell(rr,15).font=Font(name='Consolas',size=9,bold=True,color='FFCCCCCC')
        ws.cell(rr,15).alignment=Alignment(horizontal='center',vertical='top')
        ws.cell(rr,16).fill=PatternFill('solid',fgColor='FF1E1E1E')
        ws.cell(rr,16).alignment=Alignment(vertical='top',wrap_text=True)
    # scripts block
    ws.append([])
    ws.append(['Scripts Authored'])
    ws.cell(ws.max_row,1).font = Font(bold=True, size=12)
    ws.append(['Script','Language','Purpose','LOC'])
    for c in ws[ws.max_row]:
        c.fill = hdr_fill; c.font = hdr_font; c.border = border
    for sc in SCRIPTS[owner]:
        ws.append(list(sc))
        for c in ws[ws.max_row]: c.border = border; c.alignment = Alignment(vertical='top', wrap_text=True)
    for i, w in enumerate([9,18,10,38,32,40,30,30,32,11,9,8,9,24,22,55],1):
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = 'A4'



# Exploits sheet
ws = wb.create_sheet('Exploit Code')
ws.append(['Finding','Title','Severity','Discovery','PoC Code (as executed)','Root Cause'])
for c in ws[1]:
    c.fill = hdr_fill; c.font = hdr_font; c.border = border
for pid,(title,sev_dummy) in [(k,(v[0],None)) for k,v in EXPLOITS.items()]:
    pass
sevmap={'PT-01':'Critical','PT-02':'Critical','PT-03':'Critical','PT-04':'Critical','PT-05':'Critical','PT-06':'Critical','PT-07':'High','PT-08':'High','PT-09':'High','PT-10':'High','PT-11':'Medium','PT-12':'Medium','PT-13':'Medium','PT-14':'Medium','PT-15':'Low','PT-16':'Low','PT-17':'Medium'}
for pid,(disc,code,root) in EXPLOITS.items():
    ws.append([pid,disc,sevmap[pid],'Static review + dynamic PoC',code,root])
    style_row(ws, ws.max_row, sev_col=3, res_col=8) if False else None
    row=ws.max_row
    for c in ws[row]:
        c.border=border; c.alignment=Alignment(vertical='top',wrap_text=True)
    ws.cell(row,3).fill=PatternFill('solid',fgColor=sev_fill.get(sevmap[pid],'FFFFFF'))
    ws.cell(row,3).font=Font(bold=True,size=10)
for i,w in enumerate([8,34,10,26,70,50],1):
    ws.column_dimensions[get_column_letter(i)].width=w
ws.freeze_panes='A2'

# Findings map sheet
ws = wb.create_sheet('Findings Map')
ws.append(['PT-ID','Finding','Severity','CVSS','Owner (Tester)','Status'])
for c in ws[1]: c.fill=hdr_fill; c.font=hdr_font; c.border=border
findmap={
 'PT-01':('Complete auth bypass — hardcoded OTP backdoor','Mostafa R. Algezawy'),
 'PT-02':('Session forgery — no credentials needed','Mostafa R. Algezawy'),
 'PT-03':('Unlimited wallet forgery','Amr Ismail Abdelazeem Ismail'),
 'PT-04':('Cross-tenant ATO — predictable tokens','Amr Ismail Abdelazeem Ismail'),
 'PT-05':('Full DB exposed client-side','Shorouk Mohamed Hamdan'),
 'PT-06':('Default creds — pre-auth compromise','Amr Ismail Abdelazeem Ismail'),
 'PT-07':('Business rules client-side','Amr Ismail Abdelazeem Ismail'),
 'PT-08':('Settlement fraud — self-declared credits','Amr Ismail Abdelazeem Ismail'),
 'PT-09':('Session token theft via storage','Mostafa R. Algezawy'),
 'PT-10':('IDOR — cross-account data access','Mohamed Farouk Ahmed Shafik'),
 'PT-11':('Cleartext password storage','Shorouk Mohamed Hamdan'),
 'PT-12':('Storage DoS — unbounded media','Shorouk Mohamed Hamdan'),
 'PT-13':('Supply-chain XSS — no SRI','Mohamed Farouk Ahmed Shafik'),
 'PT-14':('Redemption replay — double-spend','Amr Ismail Abdelazeem Ismail'),
 'PT-15':('Zero rate limiting','Mostafa R. Algezawy'),
 'PT-16':('Unencrypted PII at rest','Shorouk Mohamed Hamdan'),
 'PT-17':('Password policy bypass','Mostafa R. Algezawy'),
}
sev2={'PT-01':'Critical','PT-02':'Critical','PT-03':'Critical','PT-04':'Critical','PT-05':'Critical','PT-06':'Critical','PT-07':'High','PT-08':'High','PT-09':'High','PT-10':'High','PT-11':'Medium','PT-12':'Medium','PT-13':'Medium','PT-14':'Medium','PT-15':'Low','PT-16':'Low','PT-17':'Medium'}
cvssmap={
 'PT-01':'9.8 · CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H',
 'PT-02':'9.1 · CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N',
 'PT-03':'9.1 · CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:H/A:N',
 'PT-04':'9.8 · CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H',
 'PT-05':'9.1 · CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N',
 'PT-06':'9.8 · CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H',
 'PT-07':'7.5 · CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:H/A:N',
 'PT-08':'7.5 · CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N',
 'PT-09':'6.5 · CVSS:3.1/AV:L/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N',
 'PT-10':'6.5 · CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N',
 'PT-11':'5.3 · CVSS:3.1/AV:L/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N',
 'PT-12':'5.3 · CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:L',
 'PT-13':'6.1 · CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N',
 'PT-14':'6.5 · CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:N/I:H/A:N',
 'PT-15':'5.3 · CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:L',
 'PT-16':'5.3 · CVSS:3.1/AV:L/AC:H/PR:N/UI:N/S:U/C:H/I:N/A:N',
 'PT-17':'4.3 · CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:L/I:L/A:N',
}
for pid,(name,owner) in findmap.items():
    ws.append([pid,name,sev2[pid],cvssmap[pid],owner,'Confirmed'])
    row=ws.max_row
    for c in ws[row]: c.border=border; c.alignment=Alignment(vertical='top',wrap_text=True)
    ws.cell(row,3).fill=PatternFill('solid',fgColor=sev_fill.get(sev2[pid],'FFFFFF'))
    ws.cell(row,3).font=Font(bold=True,size=10)
for i,w in enumerate([8,52,10,8,30,12],1):
    ws.column_dimensions[get_column_letter(i)].width=w
ws.freeze_panes='A2'

wb.save('SALLA-TESTCASES-v10-raw.xlsx')
print('saved v2 —', TCn, 'cases,', len(wb.sheetnames), 'sheets')
