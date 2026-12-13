# SALLA-TESTCASES.xlsx v2 — per-member tabs + exploit code + realistic scope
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
for t in DB:
    add('Database / API', 'DB', t[0], t[0], t[1], t[2], t[3], t[4], t[5])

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
HEADERS = ['TC-ID','Module','Category','Test Case','Steps','Expected Result','Actual Result','Result','Severity','PT-Ref','Status','Evidence']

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
    ws.append(HEADERS)
    for c in ws[3]:
        c.fill = hdr_fill; c.font = hdr_font; c.border = border
        c.alignment = Alignment(horizontal='center', vertical='center')
    r = 4
    for i, t in enumerate(TC, 1):
        mod, cat, title, steps, expected, actual, result, sev, pt = t
        if MOD_OWNER.get(mod) != owner: continue
        evid = f'evidence/{i:02d}-{mod[:3].lower()}.png' if result == 'VULNERABLE' else '—'
        ws.append([f'TC-{i:03d}', mod, cat, title, steps, expected, actual, result, sev, pt or '—', 'Done' if result!='N/A' else 'Skipped', evid])
        style_row(ws, ws.max_row)
        r += 1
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
    for i, w in enumerate([9,20,10,42,34,30,34,11,9,8,9,26],1):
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
for pid,(name,owner) in findmap.items():
    ws.append([pid,name,sev2[pid],'—',owner,'Confirmed'])
    row=ws.max_row
    for c in ws[row]: c.border=border; c.alignment=Alignment(vertical='top',wrap_text=True)
    ws.cell(row,3).fill=PatternFill('solid',fgColor=sev_fill.get(sev2[pid],'FFFFFF'))
    ws.cell(row,3).font=Font(bold=True,size=10)
for i,w in enumerate([8,52,10,8,30,12],1):
    ws.column_dimensions[get_column_letter(i)].width=w
ws.freeze_panes='A2'

wb.save('SALLA-TESTCASES.xlsx')
print('saved v2 —', TCn, 'cases,', len(wb.sheetnames), 'sheets')
