from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]

BG = RGBColor(0x0A, 0x0E, 0x14)
PANEL = RGBColor(0x11, 0x16, 0x1D)
GREEN = RGBColor(0xE0, 0x24, 0x24)
TEAL = RGBColor(0xFF, 0x55, 0x55)
WHITE = RGBColor(0xE6, 0xED, 0xF3)
GRAY = RGBColor(0x8B, 0x94, 0x9E)
RED = RGBColor(0xF8, 0x51, 0x49)
ORANGE = RGBColor(0xFB, 0x92, 0x3C)
YEL = RGBColor(0xE3, 0xB3, 0x41)
BLUE = RGBColor(0x58, 0xA6, 0xFF)
LINE = RGBColor(0x30, 0x36, 0x3D)


def slide():
    s = prs.slides.add_slide(BLANK)
    r = s.shapes.add_shape(1, 0, 0, prs.slide_width, prs.slide_height)
    r.fill.solid()
    r.fill.fore_color.rgb = BG
    r.line.fill.background()
    r.shadow.inherit = False
    return s


def txt(s, x, y, w, h, text, size=18, color=WHITE, bold=False, align=PP_ALIGN.LEFT):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = color
    r.font.name = 'Segoe UI'
    return tb


def box(s, x, y, w, h, fill=PANEL, line=None):
    r = s.shapes.add_shape(1, Inches(x), Inches(y), Inches(w), Inches(h))
    r.fill.solid()
    r.fill.fore_color.rgb = fill
    r.line.color.rgb = line or LINE
    r.line.width = Pt(1)
    r.shadow.inherit = False
    return r


def img(s, path, x, y, w=None, h=None):
    kw = {}
    if w:
        kw['width'] = Inches(w)
    if h:
        kw['height'] = Inches(h)
    return s.shapes.add_picture(path, Inches(x), Inches(y), **kw)


# Slide 1 — Cover
s = slide()
img(s, 'team-logo.png', 5.42, 1.1, 2.5, 2.5)
txt(s, 0.8, 3.85, 11.7, 0.6, 'BUGS BUNNY TEAM', 44, GREEN, True, PP_ALIGN.CENTER)
txt(s, 0.8, 4.5, 11.7, 0.5, 'PENETRATION TESTING TEAM', 18, GRAY, False, PP_ALIGN.CENTER)
txt(s, 0.8, 5.25, 11.7, 0.5, 'Salla Bug Bounty Engagement — SRT-2026-001', 20, WHITE, False, PP_ALIGN.CENTER)
txt(s, 0.8, 5.85, 11.7, 0.4, '18–29 October 2026  ·  Authorized Assessment  ·  5 Members', 14, GRAY, False, PP_ALIGN.CENTER)

# Slide 2 — Executive Summary
s = slide()
txt(s, 0.7, 0.4, 12, 0.6, 'EXECUTIVE SUMMARY', 30, GREEN, True)
txt(s, 0.7, 1.05, 12, 0.4, 'Salla recycling platform — customer & merchant mobile-web applications', 15, GRAY)
cards = [('17', 'FINDINGS', RED), ('6', 'CRITICAL', RED), ('3', 'HIGH', ORANGE),
         ('7', 'MEDIUM', YEL), ('1', 'LOW', BLUE), ('2', 'APPS', WHITE)]
for i, (num, label, col) in enumerate(cards):
    x = 0.7 + i * 2.05
    box(s, x, 1.8, 1.85, 1.5)
    txt(s, x, 1.95, 1.85, 0.7, num, 34, col, True, PP_ALIGN.CENTER)
    txt(s, x, 2.7, 1.85, 0.4, label, 11, GRAY, False, PP_ALIGN.CENTER)
box(s, 0.7, 3.7, 11.9, 2.4)
txt(s, 1.0, 3.9, 11.3, 0.5, 'HEADLINE RESULT', 13, TEAL, True)
txt(s, 1.0, 4.35, 11.3, 1.7,
    'Both applications implement authentication, session management, wallet operations and business logic entirely on the client. Every trust boundary is attacker-controlled — resulting in direct paths to account takeover and financial fraud.',
    17, WHITE)

# Slide 3 — Scope & Methodology
s = slide()
txt(s, 0.7, 0.4, 12, 0.6, 'SCOPE & METHODOLOGY', 30, GREEN, True)
box(s, 0.7, 1.3, 5.9, 4.7)
txt(s, 1.0, 1.5, 5.3, 0.4, 'IN SCOPE', 15, TEAL, True)
for i, t in enumerate(['salla-app.html — Customer/Courier app', 'salla-merchant-app.html — Merchant app',
                       'Local isolated copies only', 'Client-side code, storage, auth flows']):
    txt(s, 1.0, 2.05 + i * 0.6, 5.4, 0.4, '•  ' + t, 14, WHITE)
box(s, 6.9, 1.3, 5.7, 4.7)
txt(s, 7.2, 1.5, 5.1, 0.4, 'METHODOLOGY', 15, TEAL, True)
steps = ['Reconnaissance — target profiling', 'Static analysis — full JS/storage review',
         'Threat modeling — trust boundaries', 'Dynamic exploitation — Puppeteer/Chrome',
         'Independent QA reproduction', 'CVSS/CWE scoring + reporting']
for i, t in enumerate(steps):
    txt(s, 7.2, 2.05 + i * 0.6, 5.2, 0.4, f'{i+1}.  {t}', 14, WHITE)
txt(s, 0.7, 6.3, 12, 0.4, 'Frameworks: OWASP MASVS / MSTG  ·  OWASP Testing Guide  ·  PTES-aligned', 12, GRAY)

# Slide 4 — Critical Findings
s = slide()
txt(s, 0.7, 0.4, 12, 0.6, 'CRITICAL FINDINGS', 30, RED, True)
rows = [('PT-01', 'Hardcoded OTP 123456 — full auth bypass'),
        ('PT-02', 'Auth state forgeable via localStorage'),
        ('PT-03', 'Wallet balance tamper → 750,000 EGP forged'),
        ('PT-04', 'Predictable tokens → cross-tenant ATO'),
        ('PT-05', 'Entire backend DB client-side (plaintext creds)'),
        ('PT-06', 'Default credentials on every account')]
for i, (pid, desc) in enumerate(rows):
    y = 1.25 + i * 0.88
    box(s, 0.7, y, 11.9, 0.75)
    txt(s, 0.95, y + 0.14, 1.6, 0.4, pid, 16, RED, True)
    txt(s, 2.5, y + 0.14, 10, 0.4, desc, 15, WHITE)
txt(s, 0.7, 6.6, 12, 0.4, 'Each finding chains into financial fraud or account takeover — see report for CVSS vectors & PoCs', 12, GRAY)

# Slide 5 — High & Medium
s = slide()
txt(s, 0.7, 0.4, 12, 0.6, 'HIGH & MEDIUM FINDINGS', 30, ORANGE, True)
box(s, 0.7, 1.3, 5.9, 5.2)
txt(s, 1.0, 1.5, 5.3, 0.4, 'HIGH', 15, ORANGE, True)
for i, t in enumerate(['PT-07  Business logic client-side', 'PT-08  Courier settlement self-declared',
                       'PT-09  Token in localStorage', 'PT-10  Client-side authZ (IDOR)']):
    txt(s, 1.0, 2.0 + i * 0.75, 5.4, 0.5, t, 14, WHITE)
box(s, 6.9, 1.3, 5.7, 5.2)
txt(s, 7.2, 1.5, 5.1, 0.4, 'MEDIUM / LOW', 15, YEL, True)
for i, t in enumerate(['PT-11  Plaintext passwords', 'PT-12  Storage DoS via base64',
                       'PT-13  No SRI on 3rd-party scripts', 'PT-14  Replayable redemption codes',
                       'PT-15  No rate limiting', 'PT-16  PII unencrypted', 'PT-17  Password policy client-side']):
    txt(s, 7.2, 2.0 + i * 0.62, 5.2, 0.5, t, 14, WHITE)

# Slide 6 — Evidence: Auth & Wallet
s = slide()
txt(s, 0.7, 0.4, 12, 0.6, 'EVIDENCE — AUTH & WALLET', 28, GREEN, True)
shots = [('evidence/01-user-login.png', 'Login'), ('evidence/02-user-otp-page.png', 'OTP Page'),
         ('evidence/03-user-home-after-login.png', 'Post-Login'), ('evidence/04-user-balance-tampered.png', 'Balance Tampered'),
         ('evidence/09-user-auth-bypass-no-otp.png', 'Auth Bypass')]
for i, (f, cap) in enumerate(shots):
    col, row = i % 3, i // 3
    x, y = 0.7 + col * 4.15, 1.4 + row * 2.75
    box(s, x, y, 3.8, 2.55)
    try:
        img(s, f, x + 0.15, y + 0.15, 3.5, 1.95)
    except Exception:
        pass
    txt(s, x + 0.1, y + 2.15, 3.6, 0.3, cap, 11, GRAY, False, PP_ALIGN.CENTER)

# Slide 7 — Evidence: Merchant
s = slide()
txt(s, 0.7, 0.4, 12, 0.6, 'EVIDENCE — MERCHANT APP', 28, GREEN, True)
shots = [('evidence/05-merchant-login.png', 'Merchant Login'), ('evidence/06-merchant-products-nakheel.png', 'Products DB'),
         ('evidence/07-merchant-db-tampered.png', 'DB Tampered'), ('evidence/08-merchant-token-forgery-nile.png', 'Token Forgery ATO')]
for i, (f, cap) in enumerate(shots):
    col, row = i % 2, i // 2
    x, y = 0.7 + col * 6.15, 1.4 + row * 2.75
    box(s, x, y, 5.85, 2.55)
    try:
        img(s, f, x + 0.15, y + 0.15, 5.55, 1.95)
    except Exception:
        pass
    txt(s, x + 0.1, y + 2.15, 5.6, 0.3, cap, 11, GRAY, False, PP_ALIGN.CENTER)
box(s, 0.7, 6.05, 11.9, 0.85, PANEL, TEAL)
txt(s, 1.0, 6.2, 11.3, 0.6, 'localStorage dumps captured: user-app + merchant-app — plaintext credentials, wallet state, product DB', 14, WHITE)

# Slide 8 — Tooling
s = slide()
txt(s, 0.7, 0.4, 12, 0.6, 'TOOLING & AUTOMATION', 30, GREEN, True)
tools = [('pentest.js', 'Automated exploitation suite — Puppeteer + Chrome/Edge, built-in HTTP server, all attack modules'),
         ('PENTEST-TERMINAL.bat', 'Interactive Windows terminal — menu-driven test runner (1–6)'),
         ('verify.js', 'Regression verification of exploit primitives'),
         ('banner.js', 'CLI banner engine — 5 ASCII variants + random tips'),
         ('bugsbunny_banner.py', 'Python banner equivalent')]
for i, (name, desc) in enumerate(tools):
    y = 1.35 + i * 0.95
    box(s, 0.7, y, 11.9, 0.82)
    txt(s, 1.0, y + 0.12, 3.0, 0.5, name, 15, TEAL, True)
    txt(s, 4.1, y + 0.16, 8.3, 0.5, desc, 13, WHITE)
txt(s, 0.7, 6.2, 12, 0.4, 'Quick start:  PENTEST-TERMINAL.bat   or   node pentest.js full | customer | merchant', 14, GRAY)

# Slide 9 — Team
s = slide()
txt(s, 0.7, 0.4, 12, 0.6, 'ENGAGEMENT TEAM', 30, GREEN, True)
members = [('Mostafa R. Algezawy', 'Engagement Lead / Red Team Lead', RGBColor(0xE0, 0x24, 0x24)),
           ('Shorouk Mohamed Hamdan', 'Mobile Security Analyst', RGBColor(0xFF, 0x8A, 0x80)),
           ('Mohamed Farouk Ahmed Shafik', 'Application Security Analyst', RGBColor(0xFF, 0xB3, 0xAB)),
           ('Amr Ismail Abdelazeem Ismail', 'Penetration Tester', RGBColor(0xEF, 0x53, 0x50)),
           ('Mohamed Ahmed Elsayed Zahran', 'QA / Exploit Validation + Report', RGBColor(0xFF, 0xCC, 0xBC))]
for i, (name, role, col) in enumerate(members):
    ci, ri = i % 3, i // 3
    x, y = 0.7 + ci * 4.15, 1.5 + ri * 2.5
    box(s, x, y, 3.8, 2.2)
    txt(s, x + 0.2, y + 0.3, 3.4, 0.5, name, 15, col, True)
    txt(s, x + 0.2, y + 0.95, 3.4, 0.4, role, 12, GRAY)
img(s, 'team-logo-sm.png', 5.4, 4.3, 2.4, 2.4)
txt(s, 0.7, 6.4, 12, 0.4, '10-day engagement  ·  18–29 October 2026  ·  Bug Bounty Report SRT-2026-001', 12, GRAY)

# Slide 10 — Deliverables
s = slide()
txt(s, 0.7, 0.4, 12, 0.6, 'DELIVERABLES', 30, GREEN, True)
items = [('SALLA-PENTEST-REPORT.html', 'Full technical report — 17 findings, CVSS, PoCs'),
         ('Salla-Pentest-Report-v1.2.docx', 'Word edition with embedded evidence'),
         ('PROJECT-OVERVIEW.md', 'Complete engagement documentation'),
         ('TEAM-CHAT.html', 'Engagement communication archive'),
         ('WORKPLAN.html / .md', '10-day plan + gantt chart'),
         ('evidence/', '9 screenshots + 2 localStorage dumps')]
for i, (f, d) in enumerate(items):
    ci, ri = i % 2, i // 2
    x, y = 0.7 + ci * 6.15, 1.5 + ri * 1.55
    box(s, x, y, 5.85, 1.35)
    txt(s, x + 0.25, y + 0.22, 5.4, 0.4, f, 15, TEAL, True)
    txt(s, x + 0.25, y + 0.72, 5.4, 0.45, d, 12, GRAY)

# Slide 11 — Closing
s = slide()
img(s, 'team-logo.png', 5.42, 1.3, 2.5, 2.5)
txt(s, 0.8, 3.9, 11.7, 0.7, 'BUGS BUNNY TEAM', 40, GREEN, True, PP_ALIGN.CENTER)
txt(s, 0.8, 4.7, 11.7, 0.5, 'We find what others miss.', 20, WHITE, False, PP_ALIGN.CENTER)
txt(s, 0.8, 5.4, 11.7, 0.4, 'Bug Bounty Report SRT-2026-001  ·  Authorized Assessment', 14, GRAY, False, PP_ALIGN.CENTER)
txt(s, 0.8, 6.3, 11.7, 0.4, 'github.com/mo1234o/bugs-bunny-depi5', 13, TEAL, False, PP_ALIGN.CENTER)

prs.save('BugsBunny-Presentation-v2.pptx')
print('slides:', len(prs.slides._sldIdLst))
