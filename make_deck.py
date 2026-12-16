from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
import os

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]

BG     = RGBColor(0x0A,0x0E,0x14)
PANEL  = RGBColor(0x12,0x17,0x1F)
PANEL2 = RGBColor(0x17,0x1D,0x27)
ACCENT = RGBColor(0xE0,0x24,0x24)
TEAL   = RGBColor(0xFF,0x6B,0x6B)
WHITE  = RGBColor(0xF2,0xF5,0xF9)
GRAY   = RGBColor(0x8B,0x94,0xA3)
LINE   = RGBColor(0x2A,0x31,0x3D)
RED    = RGBColor(0xF8,0x51,0x49)
ORANGE = RGBColor(0xFB,0x92,0x3C)
YEL    = RGBColor(0xE3,0xB3,0x41)
GREEN  = RGBColor(0x3F,0xB9,0x50)
BLUE   = RGBColor(0x58,0xA6,0xFF)

SEV_C = {'critical':RED,'high':ORANGE,'medium':YEL,'low':BLUE,'info':GRAY}

def slide():
    s = prs.slides.add_slide(BLANK)
    r = s.shapes.add_shape(1,0,0,prs.slide_width,prs.slide_height)
    r.fill.solid(); r.fill.fore_color.rgb=BG; r.line.fill.background(); r.shadow.inherit=False
    # top accent bar
    b=s.shapes.add_shape(1,0,0,prs.slide_width,Inches(0.09))
    b.fill.solid(); b.fill.fore_color.rgb=ACCENT; b.line.fill.background(); b.shadow.inherit=False
    return s

def txt(s,x,y,w,h,text,size=18,color=WHITE,bold=False,align=PP_ALIGN.LEFT,font='Segoe UI',anchor=MSO_ANCHOR.TOP):
    tb=s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h))
    tf=tb.text_frame; tf.word_wrap=True; tf.vertical_anchor=anchor
    tf.margin_left=0; tf.margin_right=0; tf.margin_top=0; tf.margin_bottom=0
    lines=text.split('\n')
    for i,ln in enumerate(lines):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph()
        p.alignment=align
        r=p.add_run(); r.text=ln
        r.font.size=Pt(size); r.font.bold=bold; r.font.color.rgb=color; r.font.name=font
    return tb

def box(s,x,y,w,h,fill=PANEL,line=LINE):
    r=s.shapes.add_shape(1,Inches(x),Inches(y),Inches(w),Inches(h))
    r.fill.solid(); r.fill.fore_color.rgb=fill
    if line: r.line.color.rgb=line; r.line.width=Pt(1)
    else: r.line.fill.background()
    r.shadow.inherit=False
    return r

def chip(s,x,y,w,h,text,fill,fg=WHITE,size=11):
    if fg is None: fg=WHITE
    r=box(s,x,y,w,h,fill,None)
    tf=r.text_frame; tf.word_wrap=False
    tf.margin_left=Inches(0.08); tf.margin_right=Inches(0.08); tf.margin_top=0; tf.margin_bottom=0
    p=tf.paragraphs[0]; p.alignment=PP_ALIGN.CENTER
    rr=p.add_run(); rr.text=text; rr.font.size=Pt(size); rr.font.bold=True; rr.font.color.rgb=fg; rr.font.name='Segoe UI'
    return r

def img(s,path,x,y,w=None,h=None):
    kw={}
    if w: kw['width']=Inches(w)
    if h: kw['height']=Inches(h)
    return s.shapes.add_picture(path,Inches(x),Inches(y),**kw)

def header(s,kicker,title,sub=None):
    txt(s,0.7,0.5,11,0.4,kicker.upper(),13,ACCENT,True)
    txt(s,0.7,0.85,11.9,0.9,title,34,WHITE,True)
    if sub: txt(s,0.7,1.65,11.5,0.5,sub,15,GRAY)
    box(s,0.7,1.5 if not sub else 2.15,1.1,0.06,ACCENT,None)

def footer(s,n):
    txt(s,0.7,7.12,6,0.3,'bugs bunny team · srt-2026-001 · bugs-bunny-depi5',10,GRAY)
    txt(s,11.5,7.12,1.3,0.3,f'{n} / 9',10,GRAY,align=PP_ALIGN.RIGHT)

# ============ SLIDE 1 — COVER ============
s=slide()
img(s,'team-logo.png',0.9,0.8,1.7,1.7)
txt(s,2.8,0.95,9.5,0.5,'DEPI · ROUND 5 · VULNERABILITY ANALYST & PENETRATION TESTER',13,GRAY,True)
txt(s,2.8,1.5,9.8,1.6,'BUGS BUNNY\nTEAM',54,WHITE,True)
txt(s,2.8,3.05,9.8,0.7,'Salla Security Assessment — Full Pentest Engagement',24,TEAL,True)
txt(s,2.8,3.75,9.8,0.5,'srt-2026-001  ·  february 2026  ·  authorized engagement',15,GRAY)
box(s,2.8,4.5,4.2,0.55,PANEL2,LINE)
tf=box(s,2.8,4.5,4.2,0.55,PANEL2,LINE).text_frame
p=tf.paragraphs[0]; p.alignment=PP_ALIGN.CENTER
r=p.add_run(); r.text='207 test cases  ·  41 confirmed findings'; r.font.size=Pt(15); r.font.bold=True; r.font.color.rgb=WHITE; r.font.name='Segoe UI'
box(s,7.3,4.5,3.6,0.55,ACCENT,None)
tf=box(s,7.3,4.5,3.6,0.55,ACCENT,None).text_frame
p=tf.paragraphs[0]; p.alignment=PP_ALIGN.CENTER
r=p.add_run(); r.text='max cvss 9.8 · critical'; r.font.size=Pt(15); r.font.bold=True; r.font.color.rgb=WHITE; r.font.name='Segoe UI'
txt(s,0.9,6.5,11.5,0.4,'team: mostafa · shorouk · farouk · amr · zahran      |      repo: github.com/mo1234o/bugs-bunny-depi5',12,GRAY)
footer(s,1)

# ============ SLIDE 2 — PROJECT & SCOPE ============
s=slide(); header(s,'01 · the engagement','project & scope','what we were asked to test and under which rules')
cards=[('TARGET','salla customer app + merchant app','two production-grade mobile/web apps'),
 ('SCOPE','auth · wallet · orders · idor · api · db','full attack surface incl. backend api'),
 ('RULES','authorized pentest · srt-2026-001','no dos on prod · test env preferred · disclose responsibly'),
 ('METHOD','owasp top 10 · masvs · pt-es','static review + dynamic testing + api fuzzing')]
x=0.7
for t,b,d in cards:
    box(s,x,2.35,2.95,2.6)
    txt(s,x+0.25,2.6,2.45,0.4,t,13,ACCENT,True)
    txt(s,x+0.25,3.0,2.45,0.9,b,20,WHITE,True)
    txt(s,x+0.25,3.85,2.45,0.9,d,13,GRAY)
    x+=3.1
# scope strip
box(s,0.7,5.35,11.95,1.35,PANEL2,LINE)
txt(s,1.0,5.6,11.4,0.4,'in scope',14,TEAL,True)
txt(s,1.0,6.0,11.4,0.6,'authentication & otp  ·  session & token management  ·  wallet & payments  ·  orders / idor / bola  ·  merchant dashboard & settlement  ·  public rest api (api.salla.sa/v1)  ·  client-side storage & business logic',14,WHITE)
footer(s,2)

# ============ SLIDE 3 — TEAM ============
s=slide(); header(s,'02 · the team','who did what','five specialists, one engagement')
members=[('mostafa r. algezawy','engagement lead',35,27,'#58A6FF'),
 ('shorouk mohamed hamdan','mobile security analyst',33,25,'#3FB950'),
 ('mohamed farouk ahmed shafik','application security analyst',84,50,'#E3B341'),
 ('amr ismail abdelazeem ismail','penetration tester',50,42,'#FB923C'),
 ('mohamed ahmed elsayed zahran','qa / validation',5,4,'#F85149')]
# note: cases/vuln from earlier summary stats (pre-qa-fix); use findings counts instead
finds=[5,4,26,6,0]
x=0.7
for i,(n,r,c,v,col) in enumerate(members):
    col=RGBColor.from_string(col[1:])
    y=2.4+(i%3)*1.55; xx=x+(i//3)*6.15
    box(s,xx,y,5.9,1.4)
    bar=s.shapes.add_shape(1,Inches(xx),Inches(y),Emu(137160),Inches(1.4)); bar.fill.solid(); bar.fill.fore_color.rgb=col; bar.line.fill.background(); bar.shadow.inherit=False
    txt(s,xx+0.35,y+0.18,3.6,0.5,n,16,WHITE,True)
    txt(s,xx+0.35,y+0.72,3.6,0.35,r,12,col)
    txt(s,xx+4.0,y+0.3,1.7,0.6,str(finds[i]),30,col,True,PP_ALIGN.RIGHT)
    txt(s,xx+4.0,y+0.95,1.7,0.3,'findings',10,GRAY,False,PP_ALIGN.RIGHT)
footer(s,3)

# ============ SLIDE 4 — PROBLEM / WHY ============
s=slide(); header(s,'03 · the risk','why this mattered','what was at stake if these bugs shipped')
risks=[('MONEY','wallet forgery · settlement fraud','client-side balance edits reached settlement — direct financial loss'),
 ('IDENTITY','auth bypass · predictable tokens','hardcoded otp + forgeable sessions = full account takeover'),
 ('DATA','pii exposure · db dumps client-side','user orders, phones, addresses shipped inside the app bundle'),
 ('TRUST','idor · default creds · no rate limit','any user could read/write other tenants\' data at scale')]
x=0.7
for i,(t,b,d) in enumerate(risks):
    y=2.35+i*1.12
    box(s,x,y,11.95,0.98)
    chip(s,x+0.3,y+0.28,1.7,0.42,t,ACCENT,None,12)
    txt(s,x+2.3,y+0.14,4.2,0.7,b,17,WHITE,True)
    txt(s,x+6.6,y+0.22,5.0,0.6,d,13,GRAY)
footer(s,4)

# ============ SLIDE 5 — APPROACH ============
s=slide(); header(s,'04 · methodology','how we tested','recon to report, evidence at every step')
phases=[('01','recon & mapping','apk decompile · endpoint enum · threat model'),
        ('02','static review','js bundle · secrets · storage audit · mobSF'),
        ('03','dynamic testing','burp suite interception · otp/session attacks'),
        ('04','api & fuzzing','rest api enum · sqli/nosql · idor sweeps · jwt'),
        ('05','validation & qa','report_qa.py · evidence capture · cvss 3.1')]
x=0.7
for i,(n,t,d) in enumerate(phases):
    y=2.35+i*0.88
    box(s,x,y,11.95,0.76,PANEL2 if i%2 else PANEL,LINE)
    chip(s,x+0.3,y+0.17,0.85,0.42,n,ACCENT,None,13)
    txt(s,x+1.5,y+0.1,3.4,0.55,t,17,WHITE,True)
    txt(s,x+5.1,y+0.22,6.7,0.4,d,13,GRAY)
txt(s,0.7,6.55,11.5,0.4,'tools: burp suite · sqlmap · ffuf · nuclei · mitmproxy · devtools · postman · mobSF · playwright',12,BLUE)
footer(s,5)

# ============ SLIDE 6 — RESULTS BY NUMBERS ============
s=slide(); header(s,'05 · results','the numbers','207 cases in · 41 confirmed findings out')
stats=[('207','test cases executed','auth → api → db'),
       ('41','confirmed findings','pt-01..17 + pt-db1..24'),
       ('17','critical findings','cvss up to 9.8'),
       ('167','cases vulnerable','80.7% of test surface')]
x=0.7
for i,(n,l,d) in enumerate(stats):
    xx=x+(i%4)*3.1
    box(s,xx,2.4,2.95,2.5)
    txt(s,xx+0.3,2.75,2.4,1.1,n,52,ACCENT if i<2 else (RED if i==2 else ORANGE),True)
    txt(s,xx+0.3,3.95,2.4,0.4,l,15,WHITE,True)
    txt(s,xx+0.3,4.4,2.4,0.4,d,12,GRAY)
# severity bar
box(s,0.7,5.15,11.95,1.6,PANEL2,LINE)
txt(s,1.0,5.35,11,0.4,'findings by severity',14,WHITE,True)
sevdata=[('critical',17,RED),('high',11,ORANGE),('medium',13,YEL)]
bx=1.0; maxv=17; total=41
for name,c,col in sevdata:
    w=8.5*c/maxv
    box(s,bx,5.95,w,0.5,col,None)
    txt(s,bx,5.95,w,0.5,f'  {name} · {c}',14,WHITE,True)
    bx+=w+0.15
footer(s,6)

# ============ SLIDE 7 — TOP FINDINGS ============
s=slide(); header(s,'06 · top findings','worst of the worst','critical issues with direct impact')
tops=[('pt-01','complete auth bypass · hardcoded otp','9.8','critical'),
      ('pt-04','cross-tenant ato · predictable tokens','9.8','critical'),
      ('pt-06','default creds · pre-auth compromise','9.8','critical'),
      ('pt-02','session forgery · no credentials','9.1','critical'),
      ('pt-05','full db exposed client-side','9.1','critical'),
      ('pt-db1','sqli auth bypass · admin login','9.8','critical'),
      ('pt-db18','2fa bypass via api','9.8','critical'),
      ('pt-db10','backup file download','9.8','critical')]
for i,(fid,t,cv,sev) in enumerate(tops):
    y=2.3+(i//2)*1.18; xx=0.7+(i%2)*6.15
    box(s,xx,y,5.95,1.05)
    chip(s,xx+0.25,y+0.3,0.95,0.45,sev.upper(),SEV_C[sev],WHITE,10)
    txt(s,xx+1.45,y+0.16,3.6,0.45,t,15,WHITE,True)
    txt(s,xx+1.45,y+0.62,3.6,0.35,fid+' · cvss '+cv,12,GRAY)
    txt(s,xx+4.9,y+0.35,0.85,0.4,cv,20,SEV_C[sev],True,PP_ALIGN.RIGHT)
footer(s,7)

# ============ SLIDE 8 — EVIDENCE ============
s=slide(); header(s,'07 · evidence','proof, not claims','screenshots + api captures for every finding')
shots=[('evidence/09-user-auth-bypass-no-otp.png','auth bypass — no otp needed'),
       ('evidence/30-after-balance-forge.png','wallet forged to 750,000'),
       ('evidence/36-after-ato-nile.png','cross-tenant account takeover'),
       ('evidence/api/pt-db1-after.png','sqli → admin session (api)'),
       ('evidence/api/pt-db8-after.png','.env file exposed (api)'),
       ('evidence/37-after-db-tamper-price.png','db tamper — price 0.01')]
for i,(p,cap) in enumerate(shots):
    y=2.35+(i//3)*2.35; xx=0.7+(i%3)*4.1
    box(s,xx,y,3.85,2.15,PANEL2,LINE)
    try:
        pic=img(s,p,xx+0.15,y+0.15,3.55,1.55)
    except Exception as e:
        txt(s,xx+0.3,y+0.8,3.3,0.6,'[image]',12,GRAY,PP_ALIGN.CENTER)
    txt(s,xx+0.2,y+1.78,3.5,0.35,cap,11,TEAL)
txt(s,0.7,6.6,11.5,0.4,'full archive: 87 app screenshots + 48 api request/response captures — embedded in SALLA-PENTEST-TESTCASES.xlsx',12,GRAY)
footer(s,8)

# ============ SLIDE 9 — RECOMMENDATIONS & LINKS ============
s=slide(); header(s,'08 · next steps','fix priorities & deliverables','what we recommend + where everything lives')
box(s,0.7,2.35,5.9,4.3)
txt(s,1.0,2.6,5.3,0.5,'priority fixes',18,ACCENT,True)
fixes=['1. move all authz + business rules server-side','2. purge secrets/keys from client bundles','3. patch api: sqli, idor, jwt, exposed files','4. rate-limit + monitor auth endpoints','5. encrypt pii at rest + retention policy']
y=3.2
for f in fixes:
    txt(s,1.0,y,5.4,0.55,f,14,WHITE); y+=0.72
box(s,6.85,2.35,5.95,4.3)
txt(s,7.15,2.6,5.3,0.5,'deliverables & links',18,ACCENT,True)
dl=[('repo','github.com/mo1234o/bugs-bunny-depi5'),
    ('test cases','SALLA-PENTEST-TESTCASES.xlsx (207 cases)'),
    ('report','PENTEST-REPORT.html + SALLA-PENTEST-REPORT.html'),
    ('evidence','evidence/ — 135 captures'),
    ('slides','BugsBunny-Presentation + DEPI-Slide')]
y=3.2
for k,v in dl:
    txt(s,7.15,y,1.5,0.45,k,13,TEAL,True)
    txt(s,8.7,y,3.9,0.45,v,13,WHITE); y+=0.72
txt(s,7.15,6.35,5.3,0.4,'responsible disclosure · retest after fixes · srt-2026-001',12,GRAY)
footer(s,9)

prs.save('BugsBunny-Presentation-v3.pptx')
print('saved —',len(prs.slides._sldIdLst),'slides')
