# DEPI single-slide roadmap infographic — Bugs Bunny Team / Salla pentest
from PIL import Image, ImageDraw, ImageFont

W, H = 2560, 1440
img = Image.new('RGB', (W, H), '#F4F6FA')
d = ImageDraw.Draw(img)

# ---------- fonts ----------
F = 'C:/Windows/Fonts/'
def font(name, size):
    return ImageFont.truetype(F + name, size)

F_TITLE = font('segoeuib.ttf', 64)
F_H = font('segoeuib.ttf', 40)
F_SUB = font('segoeui.ttf', 26)
F_BODY = font('segoeui.ttf', 22)
F_SMALL = font('segoeui.ttf', 20)
F_BADGE = font('segoeuib.ttf', 22)
F_DEPI = font('segoeuib.ttf', 54)

# ---------- palette ----------
DEEP = '#16305E'      # deep blue
PURPLE = '#6C4BD8'    # purple
CYAN = '#00A8CC'      # cyan
ORANGE = '#F77F00'    # orange highlight
GREEN = '#2E9E5B'     # success
INK = '#1B2430'
MUTE = '#5A6780'
CARD = '#FFFFFF'
LINE = '#D8DEE9'

# soft vertical gradient background
top = Image.new('RGB', (W, H), '#FFFFFF')
bot = Image.new('RGB', (W, H), '#EDF1F8')
mask = Image.linear_gradient('L').resize((1, H)).resize((W, H))
img.paste(bot, (0, 0), mask)
d = ImageDraw.Draw(img)

# ---------- header ----------
# DEPI logo (official artwork) + wordmark
logo = Image.open('depi-logo.png').convert('RGBA').resize((120, 120), Image.LANCZOS)
img.paste(logo, (60, 45), logo)
d.text((200, 68), 'DEPI', font=F_DEPI, fill=DEEP)
d.text((200, 138), 'Digital Egypt Pioneers Initiative', font=F_SMALL, fill=MUTE)

# track tag
d.rounded_rectangle([430, 78, 760, 118], radius=20, outline=CYAN, width=3)
d.text((478, 84), 'Track: Cybersecurity', font=F_BADGE, fill=CYAN)

# project title right
d.text((2560 - 60, 60), 'Salla Bug Bounty', font=F_H, fill=DEEP, anchor='ra')
d.text((2560 - 60, 108), 'Engagement SRT-2026-001', font=F_SUB, fill=MUTE, anchor='ra')
d.line([60, 200, 2500, 200], fill=LINE, width=2)

# ---------- roadmap cards ----------
# (x, w, title, color, bullets, icon glyph)
cards = [
    (60,   300, 'PROJECT',        DEEP,   ['Salla Platform', 'Pentest', '18–29 Oct 2026'], 'P'),
    (410,  300, 'PROBLEM',        ORANGE, ['Client-side trust', 'Auth+Wallet+DB', 'Fraud & ATO'], '!'),
    (760,  300, 'SOLUTION',       PURPLE, ['Manual+auto', 'Puppeteer × Chrome', 'Evidence each'], 'S'),
    (1110, 300, 'FINDINGS',       '#C0392B', ['17 vulns found', '6C · 3H · 7M · 1L', 'OTP Tokens Wallet IDOR'], 'F'),
    (1460, 460, 'ARCHITECTURE',   CYAN,   ['HTML targets', '→ Node.js', '→ headless Chrome', '→ attack modules', '→ report'], 'A'),
    (1960, 300, 'TECH STACK',     DEEP,   ['Node.js', 'Puppeteer', 'JS', 'Python', 'Chrome/Edge'], 'T'),
    (2300, 200, 'TIMELINE',       PURPLE, ['D1–3 Recon', 'D4–7 Dynamic', 'D8–9 Report', 'D10 Deliver'], 'L'),
]

CARD_Y, CARD_H = 260, 620
for x, w, title, col, bullets, glyph in cards:
    d.rounded_rectangle([x, CARD_Y, x + w, CARD_Y + CARD_H], radius=20, fill=CARD,
                        outline=LINE, width=2)
    # color top bar
    d.rounded_rectangle([x, CARD_Y, x + w, CARD_Y + 10], radius=10, fill=col)
    # icon circle
    cx, cy = x + w // 2, CARD_Y + 80
    d.ellipse([cx - 42, cy - 42, cx + 42, cy + 42], fill=col)
    d.text((cx, cy), glyph, font=F_H, fill='#FFFFFF', anchor='mm')
    d.text((x + w // 2, CARD_Y + 165), title, font=F_BADGE, fill=INK, anchor='mm')
    # bullets
    ty = CARD_Y + 225
    for b in bullets:
        d.ellipse([x + 34, ty + 8, x + 42, ty + 16], fill=col)
        d.text((x + 62, ty), b, font=F_BODY, fill=INK)
        ty += 62

# ---------- arrows between cards ----------
arrow_y = CARD_Y + CARD_H // 2
for x in [360, 710, 1060, 1410, 1920, 2260]:
    d.line([x, arrow_y, x + 50, arrow_y], fill=MUTE, width=4)
    d.polygon([(x + 50, arrow_y), (x + 36, arrow_y - 9), (x + 36, arrow_y + 9)], fill=MUTE)

# ---------- deliverables + outcomes strip ----------
STRIP_Y = 940
box_y, box_h = STRIP_Y, 300
# left: deliverables
bx, bw = 60, 1200
d.rounded_rectangle([bx, box_y, bx + bw, box_y + box_h], radius=18, fill=DEEP)
d.text((bx + 30, box_y + 24), 'DELIVERABLES', font=F_BADGE, fill='#7FD4FF')
delivs = ['SALLA-PENTEST-REPORT.html + DOCX v1.2', 'evidence/ — 9 screenshots + 2 dumps',
          'pentest.js · verify.js · PENTEST-TERMINAL.bat',
          'TEAM-CHAT.html · WORKPLAN · TEAM.html',
          'Private repo: github.com/mo1234o/depi-r5']
ty = box_y + 80
for t in delivs:
    d.text((bx + 30, ty), '✔', font=F_BODY, fill=GREEN)
    d.text((bx + 70, ty), t, font=F_BODY, fill='#FFFFFF')
    ty += 44

# right: outcomes
ox, ow = 1300, 1200
d.rounded_rectangle([ox, box_y, ox + ow, box_y + box_h], radius=18, fill=CARD, outline=LINE, width=2)
d.text((ox + 30, box_y + 24), 'PROJECT OUTCOMES', font=F_BADGE, fill=DEEP)
outcomes = ['17 findings documented & reproduced', '6 critical → financial fraud paths',
            'Full remediation roadmap (P0/P1/P2)', 'Jira-style task tracker (16 tickets)',
            'Reusable automated test suite']
ty = box_y + 80
for t in outcomes:
    d.text((ox + 30, ty), '✓', font=F_BODY, fill=GREEN)
    d.text((ox + 70, ty), t, font=F_BODY, fill=INK)
    ty += 44

# ---------- footer ----------
d.text((60, 1330), 'Bugs Bunny Team  ·  Penetration Testing Team  ·  Report SRT-2026-001', font=F_SMALL, fill=MUTE)
d.text((2500, 1330), 'github.com/mo1234o/depi-r5', font=F_SMALL, fill=CYAN, anchor='ra')

img.save('DEPI-Slide.png')
print('saved DEPI-Slide.png', img.size)
