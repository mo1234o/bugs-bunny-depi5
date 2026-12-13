# DEPI single-slide roadmap infographic — Bugs Bunny Team identity
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 2560, 1440

# ---------- palette (Bugs Bunny identity: black / red / white) ----------
BG      = '#0B0E13'
BG2     = '#11151D'
CARD    = '#151A24'
CARD2   = '#1A2130'
LINE    = '#2A3242'
RED     = '#E02424'
RED_D   = '#8E1414'
WHITE   = '#F2F5F9'
MUTE    = '#8A94A6'
DIM     = '#5A6478'
CYAN    = '#4FC3F7'
ORANGE  = '#FF9800'
GREEN   = '#4CAF50'
PURPLE  = '#B388FF'

# ---------- fonts ----------
F = 'C:/Windows/Fonts/'
def font(name, size):
    return ImageFont.truetype(F + name, size)

F_BIG   = font('segoeuib.ttf', 58)
F_TITLE = font('segoeuib.ttf', 44)
F_H     = font('segoeuib.ttf', 30)
F_SUB   = font('segoeui.ttf', 24)
F_BODY  = font('segoeui.ttf', 22)
F_SMALL = font('segoeui.ttf', 19)
F_NUM   = font('segoeuib.ttf', 26)
F_DEPI  = font('segoeuib.ttf', 40)

img = Image.new('RGB', (W, H), BG)

# subtle vertical gradient
bot = Image.new('RGB', (W, H), BG2)
mask = Image.linear_gradient('L').resize((1, H)).resize((W, H))
img.paste(bot, (0, 0), mask)
d = ImageDraw.Draw(img)

# ---------- header ----------
# team logo
tlogo = Image.open('team-logo.png').convert('RGBA').resize((110, 110), Image.LANCZOS)
# circular mask for logo
maskc = Image.new('L', (110, 110), 0)
ImageDraw.Draw(maskc).ellipse([0, 0, 109, 109], fill=255)
tlogo.putalpha(Image.composite(tlogo.split()[3], Image.new('L', (110, 110), 0), maskc))
img.paste(tlogo, (56, 42), tlogo)

d.text((190, 62), 'BUGS BUNNY TEAM', font=F_BIG, fill=WHITE)
d.text((192, 128), 'Penetration Testing Team', font=F_SUB, fill=MUTE)

# right side: DEPI logo + track + report id
depi = Image.open('depi-logo.png').convert('RGBA').resize((64, 64), Image.LANCZOS)
img.paste(depi, (2380, 52), depi)
d.text((2460, 58), 'DEPI', font=F_DEPI, fill=WHITE, anchor='ra')
d.text((2460, 110), 'Digital Egypt Pioneers Initiative', font=F_SMALL, fill=MUTE, anchor='ra')
# track tag
d.rounded_rectangle([1960, 140, 2360, 184], radius=22, outline=CYAN, width=3)
d.text((2160, 150), 'Track: Cybersecurity', font=F_BODY, fill=CYAN, anchor='mm')
d.text((2460, 200), 'SRT-2026-001', font=F_H, fill=RED, anchor='ra')

d.line([56, 196, 2504, 196], fill=LINE, width=2)

# ---------- title band ----------
d.text((1280, 235), 'Salla Bug Bounty Engagement', font=F_TITLE, fill=WHITE, anchor='mm')
d.text((1280, 290), 'Authorized penetration test — customer & merchant applications  ·  18–29 October 2026', font=F_SUB, fill=MUTE, anchor='mm')

# ---------- roadmap ----------
# drawn icons: (kind, color)
def draw_icon(dd, kind, cx, cy, col):
    r = 34
    if kind == 'doc':      # project: document
        dd.rounded_rectangle([cx-20, cy-26, cx+20, cy+26], radius=4, outline=col, width=4)
        dd.line([cx-12, cy-12, cx+12, cy-12], fill=col, width=3)
        dd.line([cx-12, cy-2,  cx+8,  cy-2],  fill=col, width=3)
        dd.line([cx-12, cy+8,  cx+12, cy+8], fill=col, width=3)
    elif kind == 'warn':   # problem: warning triangle
        dd.polygon([(cx, cy-28), (cx+26, cy+20), (cx-26, cy+20)], outline=col, width=4)
        dd.line([cx, cy-14, cx, cy+4], fill=col, width=4)
        dd.ellipse([cx-3, cy+10, cx+3, cy+16], fill=col)
    elif kind == 'shield': # solution: shield
        dd.polygon([(cx, cy-28), (cx+24, cy-18), (cx+24, cy+6), (cx, cy+26), (cx-24, cy+6), (cx-24, cy-18)], outline=col, width=4)
        dd.line([cx-10, cy, cx-2, cy+10, cx+14, cy-10], fill=col, width=5)
    elif kind == 'bug':    # findings: bug/target
        dd.ellipse([cx-16, cy-16, cx+16, cy+16], outline=col, width=4)
        dd.ellipse([cx-5, cy-5, cx+5, cy+5], fill=col)
        for dx, dy in [(-24,-14),(24,-14),(-24,14),(24,14),(-14,-24),(14,-24),(-14,24),(14,24)]:
            dd.line([cx+dx*0.6, cy+dy*0.6, cx+dx, cy+dy], fill=col, width=3)
    elif kind == 'flow':   # architecture: nodes
        for nx, ny in [(cx-18, cy-14), (cx+18, cy-14), (cx, cy+16)]:
            dd.ellipse([nx-9, ny-9, nx+9, ny+9], outline=col, width=3)
        dd.line([cx-10, cy-6, cx-4, cy+8], fill=col, width=3)
        dd.line([cx+10, cy-6, cx+4, cy+8], fill=col, width=3)
    elif kind == 'code':   # stack: brackets
        dd.arc([cx-26, cy-24, cx-2, cy+24], 300, 120, fill=col, width=5)
        dd.arc([cx+2,  cy-24, cx+26, cy+24], 120, 120, fill=col, width=5)
        dd.line([cx-4, cy-14, cx-4, cy+14], fill=col, width=4)
        dd.line([cx+4, cy-14, cx+4, cy+14], fill=col, width=4)
    elif kind == 'cal':    # timeline: calendar
        dd.rounded_rectangle([cx-24, cy-20, cx+24, cy+24], radius=5, outline=col, width=4)
        dd.line([cx-24, cy-8, cx+24, cy-8], fill=col, width=3)
        dd.line([cx-12, cy-26, cx-12, cy-14], fill=col, width=4)
        dd.line([cx+12, cy-26, cx+12, cy-14], fill=col, width=4)
        dd.ellipse([cx-8, cy+2, cx-2, cy+8], fill=col)
        dd.ellipse([cx+2, cy+2, cx+8, cy+8], fill=col)

cards = [
    (56,   320, '01', 'PROJECT',      DEEP_BLUE := '#3B6FD4', 'doc',   ['Salla Platform', 'Pentest Assessment', '18–29 Oct 2026']),
    (420,  320, '02', 'PROBLEM',      ORANGE, 'warn',  ['Client-side trust', 'Auth + Wallet + DB', 'Fraud & ATO risk']),
    (784,  320, '03', 'SOLUTION',     PURPLE, 'shield',['Manual + Automated', 'Puppeteer × Chrome', 'Evidence per finding']),
    (1148, 320, '04', 'FINDINGS',     RED,    'bug',   ['17 vulnerabilities', '6C · 3H · 7M · 1L', 'OTP · Tokens · Wallet · IDOR']),
    (1512, 480, '05', 'ARCHITECTURE', CYAN,   'flow',  ['HTML targets', 'Node.js runner', 'Headless Chrome', 'Attack modules', 'Evidence → Report']),
    (2032, 300, '06', 'TECH STACK',   GREEN,  'code',  ['Node.js', 'Puppeteer', 'JavaScript', 'Python', 'Chrome / Edge']),
    (2380, 124, '07', 'TIMELINE',     RED,    'cal',   ['D1–3 Recon', 'D4–7 Dynamic', 'D8–9 Report', 'D10 Deliver']),
]

CY = 380
CH = 560
prev_end = None
for x, w, num, title, col, icon, bullets in cards:
    # connector arrow from previous card
    if prev_end is not None:
        ax = prev_end + 8
        ay = CY + CH // 2
        d.line([ax, ay, x - 10, ay], fill=DIM, width=4)
        d.polygon([(x - 10, ay), (x - 24, ay - 9), (x - 24, ay + 9)], fill=DIM)
    prev_end = x + w

    # card
    d.rounded_rectangle([x, CY, x + w, CY + CH], radius=18, fill=CARD, outline=LINE, width=2)
    d.rounded_rectangle([x, CY, x + w, CY + 8], radius=4, fill=col)
    # step number
    d.text((x + 24, CY + 26), num, font=F_NUM, fill=col)
    # icon
    draw_icon(d, icon, x + w // 2, CY + 105, col)
    # title
    if w > 200:
        d.text((x + w // 2, CY + 175), title, font=F_H, fill=WHITE, anchor='mm')
    else:
        d.text((x + w // 2, CY + 165), title, font=F_SMALL, fill=WHITE, anchor='mm')
    # bullets
    ty = CY + 225
    for b in bullets:
        d.ellipse([x + 30, ty + 7, x + 38, ty + 15], fill=col)
        # wrap-safe: shrink font for long text
        f = F_BODY if len(b) < 26 else F_SMALL
        d.text((x + 56, ty), b, font=f, fill='#DDE3EC')
        ty += 58

# ---------- bottom strip ----------
BY, BH = 1010, 280
d.rounded_rectangle([56, BY, 1290, BY + BH], radius=16, fill=CARD2, outline=LINE, width=2)
d.text((90, BY + 22), 'DELIVERABLES', font=F_H, fill=RED)
delivs = ['SALLA-PENTEST-REPORT.html + DOCX v1.2',
          'evidence/ — 9 screenshots + 2 dumps',
          'pentest.js · verify.js · PENTEST-TERMINAL.bat',
          'TEAM-CHAT.html · WORKPLAN · TEAM.html',
          'github.com/mo1234o/bugs-bunny-depi5']
ty = BY + 80
for t in delivs:
    d.text((90, ty), '>', font=F_BODY, fill=RED)
    d.text((120, ty), t, font=F_BODY, fill='#DDE3EC')
    ty += 38

d.rounded_rectangle([1330, BY, 2504, BY + BH], radius=16, fill=CARD2, outline=LINE, width=2)
d.text((1364, BY + 22), 'PROJECT OUTCOMES', font=F_H, fill=GREEN)
outcomes = ['17 findings documented & reproduced',
            '6 critical → financial fraud paths',
            'Full remediation roadmap (P0 / P1 / P2)',
            'Jira-style task tracker — 16 tickets',
            'Reusable automated test suite']
ty = BY + 80
for t in outcomes:
    d.text((1364, ty), '✓', font=F_BODY, fill=GREEN)
    d.text((1400, ty), t, font=F_BODY, fill='#DDE3EC')
    ty += 38

# ---------- footer ----------
d.line([56, 1330, 2504, 1330], fill=LINE, width=1)
d.text((56, 1352), 'Bugs Bunny Team  ·  Penetration Testing Team  ·  Bug Bounty Report SRT-2026-001', font=F_SMALL, fill=DIM)
d.text((2504, 1352), 'github.com/mo1234o/bugs-bunny-depi5', font=F_SMALL, fill=CYAN, anchor='ra')

img.save('DEPI-Slide.png')
print('saved DEPI-Slide.png')
