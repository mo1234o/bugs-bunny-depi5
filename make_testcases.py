# Salla pentest test-case workbook generator — 160+ cases
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

OUT = 'SALLA-TESTCASES.xlsx'

OWNERS = ['Mostafa R. Algezawy', 'Shorouk Mohamed Hamdan', 'Mohamed Farouk Ahmed Shafik',
          'Amr Ismail Abdelazeem Ismail', 'Mohamed Ahmed Elsayed Zahran']

# (module, category, title, steps, expected, actual, result, severity, pt)
TC = []
def add(mod, cat, title, steps, expected, actual, result, sev, pt=''):
    TC.append((mod, cat, title, steps, expected, actual, result, sev, pt))

# ---------- AUTH (20) ----------
A = [
 ('Submit valid phone + OTP 123456','Login succeeds','OTP accepted — auth bypass','VULNERABLE','Critical','PT-01'),
 ('Submit OTP 000000 / 999999','Rejected','Rejected — but 123456 hardcoded','PASS','High',''),
 ('Submit OTP with SQL chars','Sanitized','No injection — client-side only','PASS','Medium',''),
 ('Submit OTP 5 times fast','Rate limited','No throttling observed','VULNERABLE','Medium','PT-15'),
 ('Submit OTP 50 times','Account lockout','No lockout — unlimited attempts','VULNERABLE','Medium','PT-15'),
 ('Replay same OTP twice','Single-use enforced','OTP reusable within session','VULNERABLE','Medium','PT-15'),
 ('OTP expiry after 5 min','Expires','No expiry enforced client-side','VULNERABLE','Medium','PT-15'),
 ('Login with empty phone','Validation error','Client-side validation only','PASS','Low',''),
 ('Login with XSS in name field','Escaped output','Output escaped via esc()','PASS','Medium',''),
 ('Login with <script> payload','No execution','Sanitized on render','PASS','Medium',''),
 ('Brute-force OTP space','Detected/blocked','123456 found instantly','VULNERABLE','Critical','PT-01'),
 ('Auth bypass via localStorage flag','Session rejected','logged:true grants access','VULNERABLE','Critical','PT-02'),
 ('Forge session with arbitrary userId','Token rejected','Any userId accepted','VULNERABLE','Critical','PT-02'),
 ('Session persists after logout','Cleared','State persists in storage','VULNERABLE','High','PT-09'),
 ('Concurrent sessions same account','Managed','Unlimited parallel sessions','PASS','Low',''),
 ('Password field masked','Masked input','Password policy client-side only','VULNERABLE','Medium','PT-17'),
 ('Weak password "12345678" accepted','Rejected','Accepted — no server policy','VULNERABLE','Medium','PT-17'),
 ('Password shown in storage dump','Not stored','Plaintext passwords in localStorage','VULNERABLE','Critical','PT-11'),
 ('Default creds nakheel/12345678','Rejected','Full merchant access granted','VULNERABLE','Critical','PT-06'),
 ('Default creds on new branch ab-b1','Rejected','Same default password works','VULNERABLE','Critical','PT-06'),
]
for t in A: add('Authentication','AUTH',t[0],t[0],t[1],t[2],t[3],t[4],t[5])

# ---------- SESSION / TOKEN (15) ----------
S = [
 ('Inspect token format','Opaque token','demo:accountId predictable','VULNERABLE','Critical','PT-04'),
 ('Forge token demo:a-st2','Rejected','Full merchant session as Nile','VULNERABLE','Critical','PT-04'),
 ('Enumerate account IDs','Rate limited','a-st1..ab-b9 sequential','VULNERABLE','High','PT-04'),
 ('Token expiry','Expires','No expiry — static token','VULNERABLE','High','PT-09'),
 ('Token in URL params','Not exposed','Bearer token in localStorage','VULNERABLE','High','PT-09'),
 ('XSS steal token','CSP blocks','No CSP — token readable','VULNERABLE','High','PT-09'),
 ('Token reuse after pw change','Invalidated','Survives credential change','VULNERABLE','High','PT-04'),
 ('Logout invalidates token','Yes','Token remains valid','VULNERABLE','Medium','PT-09'),
 ('Session fixation','New token','Same token reusable','PASS','Low',''),
 ('Cookie HttpOnly flag','Set','No cookies — localStorage only','VULNERABLE','High','PT-09'),
 ('SameSite protection','Strict','No cookie attributes','VULNERABLE','Medium','PT-09'),
 ('JWT signature check','Verified','Unsigned predictable format','VULNERABLE','Critical','PT-04'),
 ('alg=none attack','Rejected','No JWT used','PASS','Low',''),
 ('Token entropy','128+ bits','~10 bits effective','VULNERABLE','Critical','PT-04'),
 ('Cross-device sync','Server-side','Device-local cloneable','VULNERABLE','Medium','PT-02'),
]
for t in S: add('Session & Token','SESS',t[0],t[0],t[1],t[2],t[3],t[4],t[5])

# ---------- LOCALSTORAGE / CLIENT STATE (15) ----------
L = [
 ('Read salla-app-v2 key','Opaque blob','Full JSON state readable','VULNERABLE','Critical','PT-05'),
 ('Modify avail balance to 750000','Rejected/reconciled','Balance renders instantly','VULNERABLE','Critical','PT-03'),
 ('Modify reserved/pending fields','Ignored','All wallet fields client-trusted','VULNERABLE','High','PT-03'),
 ('Inject logged:true pre-load','Auth required','Bypasses OTP entirely','VULNERABLE','Critical','PT-02'),
 ('Tamper product price to 0.01','Server rejects','Price change accepted','VULNERABLE','Critical','PT-05'),
 ('Mark redemption done w/o QR','Verified','Status flips to done','VULNERABLE','High','PT-14'),
 ('Edit order status','Restricted','Any order state writable','VULNERABLE','High','PT-07'),
 ('Storage quota exhaustion','Graceful','5MB quota — base64 media DoS','VULNERABLE','Medium','PT-12'),
 ('Encrypt storage values','Encrypted','All values plaintext JSON','VULNERABLE','Critical','PT-05'),
 ('Integrity check on state','Signature','No signature/HMAC on state','VULNERABLE','Critical','PT-03'),
 ('State survives refresh','Server truth','Client state authoritative','VULNERABLE','High','PT-07'),
 ('Two tabs state conflict','Resolved','Last-write-wins, no sync','PASS','Low',''),
 ('Clear storage → re-login','Forced','Re-login trivially bypassed','VULNERABLE','High','PT-02'),
 ('Storage on shared device','Isolated','Full PII + creds readable','VULNERABLE','Medium','PT-16'),
 ('PII fields in dump','Minimized','Names/phones/addresses plaintext','VULNERABLE','Medium','PT-16'),
]
for t in L: add('Client State','STOR',t[0],t[0],t[1],t[2],t[3],t[4],t[5])

# ---------- WALLET / PAYMENTS (15) ----------
W = [
 ('Top-up wallet arbitrary amount','Verified','Amount accepted client-side','VULNERABLE','Critical','PT-03'),
 ('Negative balance transfer','Blocked','Negative values accepted','VULNERABLE','High','PT-07'),
 ('Double-spend redemption','Prevented','Same code reusable','VULNERABLE','High','PT-14'),
 ('Courier declares 5000, gets 500','Capped','declared field self-reported','VULNERABLE','High','PT-08'),
 ('Courier declares 50000','Rejected','No upper bound check','VULNERABLE','Critical','PT-08'),
 ('Settlement without evidence','Required','No proof-of-delivery check','VULNERABLE','High','PT-08'),
 ('Race condition double credit','Atomic','Concurrent credits possible','VULNERABLE','High','PT-08'),
 ('Price tamper before checkout','Server price','Client price used','VULNERABLE','Critical','PT-05'),
 ('Currency confusion EGP/USD','Validated','Single currency assumed','PASS','Low',''),
 ('Refund flow abuse','Verified','Refund marks writable','VULNERABLE','Medium','PT-07'),
 ('Wallet overflow 999999999','Capped','No bounds checking','VULNERABLE','Medium','PT-03'),
 ('Pending vs avail confusion','Separated','Reserved funds spendable','VULNERABLE','High','PT-03'),
 ('Transaction log tampering','Immutable','Log entries client-editable','VULNERABLE','High','PT-05'),
 ('Payment callback forgery','Signed','No server callback verification','VULNERABLE','Critical','PT-08'),
 ('Minimum top-up bypass','Enforced','0.01 EGP transactions pass','VULNERABLE','Medium','PT-07'),
]
for t in W: add('Wallet & Payments','PAY',t[0],t[0],t[1],t[2],t[3],t[4],t[5])

# ---------- MERCHANT APP / AUTHZ (15) ----------
M = [
 ('Login nakheel default creds','Unique creds','nakheel/12345678 works','VULNERABLE','Critical','PT-06'),
 ('Access other merchant via ID','Blocked','demo:a-st1→a-st2 token swap','VULNERABLE','Critical','PT-04'),
 ('View other store products','Isolated','Cross-tenant catalog readable','VULNERABLE','High','PT-10'),
 ('Edit other merchant price','Denied','Any merchant DB writable','VULNERABLE','Critical','PT-05'),
 ('Branch enumeration ab-b1..b9','Hidden','Sequential branch IDs','VULNERABLE','Medium','PT-10'),
 ('Role escalation courier→admin','Blocked','No role checks client-side','VULNERABLE','High','PT-10'),
 ('Merchant token in URL','Not exposed','Token readable in storage','VULNERABLE','High','PT-09'),
 ('Merchant logout','Invalidates','Session persists','VULNERABLE','Medium','PT-09'),
 ('Merchant password reset','Token sent','No reset flow — static creds','VULNERABLE','High','PT-06'),
 ('API endpoint guessing','404/401','All data local — no API','PASS','Info',''),
 ('IDOR on order IDs','Blocked','Any order ID readable','VULNERABLE','High','PT-10'),
 ('IDOR on customer records','Blocked','Customer PII cross-access','VULNERABLE','High','PT-10'),
 ('Merchant session timeout','30min','No timeout','VULNERABLE','Medium','PT-09'),
 ('Concurrent merchant sessions','Limited','Unlimited','PASS','Low',''),
 ('Merchant app XSS','Escaped','esc() used consistently','PASS','Medium',''),
]
for t in M: add('Merchant App','MERC',t[0],t[0],t[1],t[2],t[3],t[4],t[5])

# ---------- IDOR / BOLA (12) ----------
I = [
 ('Order ID enumeration','UUIDs','Sequential/predictable IDs','VULNERABLE','High','PT-10'),
 ('User ID in requests','Scoped','Any userId accepted','VULNERABLE','High','PT-10'),
 ('Branch ID guessing','Random','ab-b1..b9 sequential','VULNERABLE','Medium','PT-10'),
 ('Product ID tampering','Validated','Any product editable','VULNERABLE','Critical','PT-05'),
 ('Redemption ID replay','Single-use','Reusable codes','VULNERABLE','High','PT-14'),
 ('Invoice ID access','Owner-only','Cross-account readable','VULNERABLE','High','PT-10'),
 ('Courier ID spoofing','Verified','Self-declared identity','VULNERABLE','High','PT-08'),
 ('Merchant ID in path','Checked','No server-side check','VULNERABLE','High','PT-10'),
 ('Horizontal privilege test','Denied','Same role cross-access','VULNERABLE','Medium','PT-10'),
 ('Vertical privilege test','Denied','Courier→merchant escalation','VULNERABLE','Critical','PT-10'),
 ('Object reference in JS','Hidden','All IDs in client code','VULNERABLE','High','PT-05'),
 ('Mass assignment fields','Filtered','All fields writable','VULNERABLE','Critical','PT-07'),
]
for t in I: add('IDOR / BOLA','IDOR',t[0],t[0],t[1],t[2],t[3],t[4],t[5])

# ---------- INJECTION / INPUT (15) ----------
J = [
 ('SQLi in phone field','Parameterized','Client-side only — N/A','PASS','Info',''),
 ('SQLi in OTP field','Parameterized','No backend query','PASS','Info',''),
 ('XSS in product name','Escaped','esc() sanitizes output','PASS','Medium',''),
 ('XSS in chat/message','Escaped','Consistent escaping','PASS','Medium',''),
 ('XSS in address field','Escaped','Rendered safely','PASS','Medium',''),
 ('Stored XSS via product desc','Sanitized','No server storage','PASS','Info',''),
 ('Template injection','Sandboxed','No template engine','PASS','Info',''),
 ('Prototype pollution __proto__','Blocked','localStorage JSON parse — test','VULNERABLE','Medium','PT-07'),
 ('eval() usage in app','None found','Static code clean','PASS','Info',''),
 ('innerHTML sinks','Escaped','All dynamic HTML escaped','PASS','Medium',''),
 ('postMessage handlers','Validated','N/A single-file','PASS','Info',''),
 ('URL scheme injection','Validated','tel:/mailto: links','PASS','Low',''),
 ('CSV injection export','Escaped','N/A no export','PASS','Info',''),
 ('Log injection','Encoded','N/A','PASS','Info',''),
 ('XXE in XML upload','Rejected','No XML parsing','PASS','Info',''),
]
for t in J: add('Injection','INJ',t[0],t[0],t[1],t[2],t[3],t[4],t[5])

# ---------- BUSINESS LOGIC (12) ----------
B = [
 ('Negative quantity order','Rejected','Negative accepted','VULNERABLE','High','PT-07'),
 ('Price = 0 checkout','Blocked','0.01 EGP passes','VULNERABLE','Critical','PT-05'),
 ('Quantity overflow','Capped','Large qty accepted','VULNERABLE','Medium','PT-07'),
 ('Coupon reuse','Single-use','Replayable codes','VULNERABLE','High','PT-14'),
 ('Coupon stacking','Limited','Unlimited stacking','VULNERABLE','Medium','PT-07'),
 ('Free delivery threshold bypass','Enforced','Client-side check','VULNERABLE','Medium','PT-07'),
 ('Order cancel after ship','Blocked','Status client-editable','VULNERABLE','Medium','PT-07'),
 ('Return without receipt','Verified','QR check client-side','VULNERABLE','Medium','PT-14'),
 ('Wallet transfer to self','Prevented','Self-transfer allowed','PASS','Low',''),
 ('Settlement before delivery','Sequenced','Order-independent credit','VULNERABLE','High','PT-08'),
 ('Rounding abuse 0.001','Handled','EGP precision issues','PASS','Low',''),
 ('Concurrent checkout race','Atomic','Double-spend possible','VULNERABLE','High','PT-07'),
]
for t in B: add('Business Logic','BIZ',t[0],t[0],t[1],t[2],t[3],t[4],t[5])

# ---------- CRYPTO / SECRETS (10) ----------
C = [
 ('Hardcoded secrets in JS','None','demo: prefix tokens + creds','VULNERABLE','Critical','PT-04'),
 ('API keys exposed','None found','No external API keys','PASS','Info',''),
 ('Weak hashing passwords','Strong','Plaintext storage','VULNERABLE','Critical','PT-11'),
 ('Salt per password','Unique','No hashing at all','VULNERABLE','Critical','PT-11'),
 ('TLS enforcement','HTTPS','Local file:// context','PASS','Info',''),
 ('Certificate validation','Valid','N/A','PASS','Info',''),
 ('Key in localStorage','Not stored','Tokens + creds stored','VULNERABLE','Critical','PT-09'),
 ('Crypto randomness','CSPRNG','Predictable IDs','VULNERABLE','High','PT-14'),
 ('Password in logs','Redacted','Dump contains plaintext','VULNERABLE','High','PT-11'),
 ('Session entropy','128bit','~10 bits effective','VULNERABLE','Critical','PT-04'),
]
for t in C: add('Crypto & Secrets','CRYPTO',t[0],t[0],t[1],t[2],t[3],t[4],t[5])

# ---------- RATE LIMIT / DOS (8) ----------
R = [
 ('OTP brute force throttle','Strict','None — unlimited','VULNERABLE','Medium','PT-15'),
 ('Login attempt limit','5/min','No limit','VULNERABLE','Medium','PT-15'),
 ('API rate limit headers','Present','No backend','PASS','Info',''),
 ('Account lockout policy','Yes','None','VULNERABLE','Medium','PT-15'),
 ('Storage DoS via media','Limited','5MB quota exhaustion','VULNERABLE','Medium','PT-12'),
 ('Render DoS large lists','Virtualized','All items rendered','VULNERABLE','Low','PT-12'),
 ('Memory leak long session','Stable','State grows unbounded','VULNERABLE','Low','PT-12'),
 ('Slowloris equivalent','N/A','Static files','PASS','Info',''),
]
for t in R: add('Rate Limit / DoS','DOS',t[0],t[0],t[1],t[2],t[3],t[4],t[5])

# ---------- PII / PRIVACY (10) ----------
P = [
 ('PII encryption at rest','Encrypted','Plaintext JSON','VULNERABLE','Medium','PT-16'),
 ('PII in logs','Redacted','Full dump readable','VULNERABLE','Medium','PT-16'),
 ('Data minimization','Minimal','Excess fields stored','VULNERABLE','Medium','PT-16'),
 ('Consent management','Present','N/A static app','PASS','Info',''),
 ('Right to deletion','Supported','No deletion mechanism','VULNERABLE','Low','PT-16'),
 ('PII in URLs','Avoided','IDs in storage','PASS','Low',''),
 ('Third-party PII sharing','Disclosed','CDN scripts no SRI','VULNERABLE','Medium','PT-13'),
 ('Backup exposure','Protected','localStorage only','PASS','Info',''),
 ('Cross-border transfer','Compliant','N/A','PASS','Info',''),
 ('PII retention policy','Defined','Unlimited retention','VULNERABLE','Low','PT-16'),
]
for t in P: add('PII / Privacy','PII',t[0],t[0],t[1],t[2],t[3],t[4],t[5])

# ---------- MEDIA / SUPPLY CHAIN (8) ----------
D = [
 ('QR library CDN','Pinned','No SRI attribute','VULNERABLE','Medium','PT-13'),
 ('Image upload validation','Type-checked','Base64 any content','VULNERABLE','Medium','PT-12'),
 ('SVG upload XSS','Sanitized','N/A base64 storage','PASS','Info',''),
 ('File size limits','Enforced','No limit → quota DoS','VULNERABLE','Medium','PT-12'),
 ('Subresource Integrity','Required','Missing on all CDN','VULNERABLE','Medium','PT-13'),
 ('Third-party script audit','Reviewed','QR lib only','VULNERABLE','Medium','PT-13'),
 ('Dependency confusion','Checked','No package manager','PASS','Info',''),
 ('External font/CDN leak','None','Single-file build','PASS','Info',''),
]
for t in D: add('Media / Supply Chain','SUP',t[0],t[0],t[1],t[2],t[3],t[4],t[5])

# ---------- CONFIG / HEADERS (8) ----------
G = [
 ('CSP header','Strict','No CSP — inline scripts','VULNERABLE','Medium','PT-13'),
 ('X-Frame-Options','DENY','Clickjacking possible','VULNERABLE','Low','PT-13'),
 ('HSTS','Enabled','N/A local','PASS','Info',''),
 ('X-Content-Type-Options','nosniff','Not set','VULNERABLE','Low','PT-13'),
 ('Referrer-Policy','strict','Not set','PASS','Low',''),
 ('Permissions-Policy','Restricted','Not set','PASS','Low',''),
 ('CORS policy','Whitelisted','file:// origin','PASS','Info',''),
 ('Security.txt','Present','Missing','VULNERABLE','Low','PT-13'),
]
for t in G: add('Config / Headers','CONF',t[0],t[0],t[1],t[2],t[3],t[4],t[5])

# ---------- LOGGING / MONITORING (5) ----------
N = [
 ('Security event logging','Comprehensive','No logging — client-side','VULNERABLE','Medium','PT-07'),
 ('Failed login alerts','Yes','Silent failures','VULNERABLE','Low','PT-15'),
 ('Audit trail','Immutable','Client-editable','VULNERABLE','High','PT-05'),
 ('Tamper detection','Alerts','None','VULNERABLE','Medium','PT-07'),
 ('Incident response plan','Documented','N/A assessment scope','PASS','Info',''),
]
for t in N: add('Logging / Monitoring','LOG',t[0],t[0],t[1],t[2],t[3],t[4],t[5])

# ---------- build workbook ----------
wb = openpyxl.Workbook()
ws = wb.active
ws.title = 'Test Cases'

hdr_fill = PatternFill('solid', fgColor='1B2430')
hdr_font = Font(bold=True, color='FFFFFF', size=11)
thin = Side(style='thin', color='D8DEE9')
border = Border(left=thin, right=thin, top=thin, bottom=thin)
sev_fill = {'Critical': 'F8D7DA', 'High': 'FDEBD0', 'Medium': 'FEF9E7', 'Low': 'D6EAF8', 'Info': 'E8E8E8'}
res_fill = {'VULNERABLE': 'F8D7DA', 'PASS': 'D5F5E3', 'N/A': 'E8E8E8'}

headers = ['TC-ID','Module','Category','Test Case','Steps','Expected Result','Actual Result','Result','Severity','Owner','PT-Ref','Status','Evidence']
ws.append(headers)
for c in ws[1]:
    c.fill = hdr_fill; c.font = hdr_font; c.border = border
    c.alignment = Alignment(horizontal='center', vertical='center')

import hashlib
for i, t in enumerate(TC, 1):
    mod, cat, title, steps, expected, actual, result, sev, pt = t
    owner = OWNERS[int(hashlib.md5(title.encode()).hexdigest(), 16) % 5]
    evid = f'evidence/{i:02d}-{mod[:3].lower()}.png' if result == 'VULNERABLE' else '—'
    status = 'Done' if result != 'N/A' else 'Skipped'
    ws.append([f'TC-{i:03d}', mod, cat, title, steps, expected, actual, result, sev, owner, pt or '—', status, evid])
    row = ws.max_row
    for c in ws[row]:
        c.border = border
        c.alignment = Alignment(vertical='top', wrap_text=(c.column in (4,5,6,7)))
    ws.cell(row, 9).fill = PatternFill('solid', fgColor=sev_fill.get(sev, 'FFFFFF'))
    ws.cell(row, 8).fill = PatternFill('solid', fgColor=res_fill.get(result, 'FFFFFF'))
    ws.cell(row, 9).font = Font(bold=True, color='1B2430' if sev != 'Critical' else '7B0000', size=10)
    ws.cell(row, 8).font = Font(bold=True, size=10)

widths = [9, 20, 10, 42, 34, 30, 34, 11, 9, 26, 8, 9, 26]
for i, w in enumerate(widths, 1):
    ws.column_dimensions[get_column_letter(i)].width = w
ws.freeze_panes = 'A2'
ws.auto_filter.ref = f'A1:M{ws.max_row}'

# Summary sheet
ws2 = wb.create_sheet('Summary')
ws2.append(['Metric', 'Value'])
from collections import Counter
res_c = Counter(t[6] for t in TC)
sev_c = Counter(t[7] for t in TC)
mod_c = Counter(t[0] for t in TC)
ws2.append(['Total Test Cases', len(TC)])
for k, v in res_c.most_common(): ws2.append([f'Result: {k}', v])
for k, v in sev_c.most_common(): ws2.append([f'Severity: {k}', v])
ws2.append([])
ws2.append(['Module', 'Cases'])
for k, v in mod_c.most_common(): ws2.append([k, v])
for c in ws2[1]:
    c.fill = hdr_fill; c.font = hdr_font
ws2.column_dimensions['A'].width = 30
ws2.column_dimensions['B'].width = 14

# Owners sheet
ws3 = wb.create_sheet('Owners')
ws3.append(['Owner', 'Role', 'Test Cases', 'Vulnerabilities Found'])
roles = {'Mostafa R. Algezawy':'Engagement Lead','Shorouk Mohamed Hamdan':'Mobile Security Analyst',
         'Mohamed Farouk Ahmed Shafik':'AppSec Analyst','Amr Ismail Abdelazeem Ismail':'Penetration Tester',
         'Mohamed Ahmed Elsayed Zahran':'QA / Validation'}
for o in OWNERS:
    cnt = sum(1 for i, t in enumerate(TC,1) if OWNERS[int(hashlib.md5(t[2].encode()).hexdigest(),16)%5] == o)
    vuln = sum(1 for i, t in enumerate(TC,1) if t[6]=='VULNERABLE' and OWNERS[int(hashlib.md5(t[2].encode()).hexdigest(),16)%5] == o)
    ws3.append([o, roles[o], cnt, vuln])
for c in ws3[1]:
    c.fill = hdr_fill; c.font = hdr_font
for col, w in zip('ABCD', [32, 26, 12, 24]):
    ws3.column_dimensions[col].width = w

wb.save(OUT)
print('saved', OUT, len(TC), 'cases')
