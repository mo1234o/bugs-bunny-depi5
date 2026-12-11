#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
bugsbunny_banner.py: beta3 banners beta3 Bugs Bunny Penetration Testing Team.

Est5dam:
    python3 bugsbunny_banner.py          banner 3ando m3a tip 3ando
    python3 bugsbunny_banner.py -n 3     banner raqam 3
    python3 bugsbunny_banner.py --list   kol el banners
    python3 bugsbunny_banner.py --all    kol el banners wa tefa roAy2an
    python3 bugsbunny_banner.py --tip    tip wa7do bas
    python3 bugsbunny_banner.py --no-color

Import:
    from bugsbunny_banner import show_banner
    show_banner()
"""

import os
import random
import sys

# ===== font saghir 5 soTof beta3 el 7orof (A Z 0 9 space) =====
FONT = {
 'A': [" ### ","#   #","#####","#   #","#   #"],
 'B': ["#### ","#   #","#### ","#   #","#### "],
 'C': [" ####","#    ","#    ","#    "," ####"],
 'D': ["#### ","#   #","#   #","#   #","#### "],
 'E': ["#####","#    ","#### ","#    ","#####"],
 'F': ["#####","#    ","#### ","#    ","#    "],
 'G': [" ####","#    ","#  ##","#   #"," ####"],
 'H': ["#   #","#   #","#####","#   #","#   #"],
 'I': ["#####","  #  ","  #  ","  #  ","#####"],
 'J': ["#####","    #","    #","#   #"," ### "],
 'K': ["#   #","#  # ","###  ","#  # ","#   #"],
 'L': ["#    ","#    ","#    ","#    ","#####"],
 'M': ["#   #","## ##","# # #","#   #","#   #"],
 'N': ["#   #","##  #","# # #","#  ##","#   #"],
 'O': [" ### ","#   #","#   #","#   #"," ### "],
 'P': ["#### ","#   #","#### ","#    ","#    "],
 'Q': [" ### ","#   #","# # #","#  # "," ## #"],
 'R': ["#### ","#   #","#### ","#  # ","#   #"],
 'S': [" ####","#    "," ### ","    #","#### "],
 'T': ["#####","  #  ","  #  ","  #  ","  #  "],
 'U': ["#   #","#   #","#   #","#   #"," ### "],
 'V': ["#   #","#   #","#   #"," # # ","  #  "],
 'W': ["#   #","#   #","# # #","## ##","#   #"],
 'X': ["#   #"," # # ","  #  "," # # ","#   #"],
 'Y': ["#   #"," # # ","  #  ","  #  ","  #  "],
 'Z': ["#####","   # ","  #  "," #   ","#####"],
 '0': [" ### ","#  ##","# # #","##  #"," ### "],
 '1': ["  #  "," ##  ","  #  ","  #  ","#####"],
 '2': [" ### ","#   #","  ## "," #   ","#####"],
 '3': ["#### ","    #"," ### ","    #","#### "],
 '4': ["   # ","  ## "," # # ","#####","   # "],
 '5': ["#####","#    ","#### ","    #","#### "],
 '6': [" ### ","#    ","#### ","#   #"," ### "],
 '7': ["#####","    #","   # ","  #  "," #   "],
 '8': [" ### ","#   #"," ### ","#   #"," ### "],
 '9': [" ### ","#   #"," ####","    #"," ### "],
 ' ': ["     ","     ","     ","     ","     "],
 '-': ["     ","     ","#####","     ","     "],
 '.': ["     ","     ","     "," ##  "," ##  "],
}


def big_text(text):
    """Render text with the 5-row font. Returns list of lines."""
    rows = ["", "", "", "", ""]
    for ch in text.upper():
        glyph = FONT.get(ch, FONT[' '])
        for i in range(5):
            rows[i] += glyph[i] + " "
    return rows


# ===== tools el alwan =====
USE_COLOR = True

def _wrap(color, text):
    if not USE_COLOR or not sys.stdout.isatty() and os.environ.get('NO_COLOR'):
        return text
    return f"\033[{color}m{text}\033[0m"

def green(t):  return _wrap('32', t)
def cyan(t):   return _wrap('36', t)
def yellow(t): return _wrap('33', t)
def red(t):    return _wrap('31', t)
def bold(t):   return _wrap('1', t)


# ===== rasem beta3 el arnab =====
BUNNY_HOODIE = r'''
                    __  __
                   /  \/  \
                  | ()  () |
                  |   \/   |
                   \  ||  /
                 .-''  ''-.
                /  _    _  \
               |  | |  | |  |
               |  |_|  |_|  |
                \   ___   /
                 '-.____.-'
            .-"""-.        .-"""-.
           /  .-"""-.    .-"""-.  \
          |  /  o o  \  /  o o  \  |
          | |   \_/   ||   \_/   | |
           \ \       /  \       / /
            \ '-...-'    '-...-'
             '-.____._______.-'
               |  |  |  |
            ___|__|__|__|___
           /                 \
          |    BUGS BUNNY     |
          |  PENETRATION TEAM |
           \_________________/
'''

BUNNY_SMALL = r"""
        (\   /
         )_( )
        (      )
       (        )
      (  What's up, Doc?  )
       (______________)
"""


def banner_logo_screen():
    lines = [
        '=' * 64,
        '   [ BUGS BUNNY SECURITY TERMINAL ]',
        '=' * 64,
        '',
        '   [ scanning..            .......... OK ]',
        '   [ vulnerabilities      .......... 17 ]',
        '   [ exploit found        .......... YES ]',
        '   [ access granted       .......... ROOT ]',
        '',
        '=' * 64,
        '   Bugs Bunny Penetration Testing Team',
        '=' * 64,
    ]
    return '\n'.join(lines)


def banner_metasploit():
    exploits = random.randint(1200, 4800)
    scanners = random.randint(300, 900)
    payloads = random.randint(800, 2500)
    ver = f"1.{random.randint(0,9)}.{random.randint(0,9)}"
    lines = [
        '=' * 64,
        f'=[ bugsbunny v{ver} ]' + '=' * (64 - len(f'=[ bugsbunny v{ver} ]')),
        '   Bugs Bunny Penetration Testing Team',
        '=' * 64,
        f'   exploits : {exploits}',
        f'   scanners : {scanners}',
        f'   payloads : {payloads}',
        f'   uptime   : {random.randint(1,72)}h {random.randint(0,59)}m',
        '=' * 64,
    ]
    return '\n'.join(lines)


def banner_big_name():
    name = big_text('BUGS BUNNY')
    sub = big_text('PENETRATION TESTING TEAM')
    lines = ['=' * 70]
    lines += [green(l) for l in name]
    lines.append('')
    lines += [cyan(l) for l in sub]
    lines.append('=' * 70)
    return '\n'.join(lines)


def banner_terminal_screen():
    return banner_logo_screen()


def banner_small_bunny():
    lines = [yellow(BUNNY_SMALL.strip('\n')), '', green("   What's up, Doc?")]
    return '\n'.join(lines)


TIPS = [
    'Tip: enumerate first, exploit second - recon beats luck.',
    'Tip: never trust client-side validation; the server is the only truth.',
    'Tip: localStorage is not a vault - tokens there are already lost.',
    'Tip: hardcoded secrets ship to every user; rotate, don\'t embed.',
    'Tip: predictable IDs are enumerable IDs - use unguessable tokens.',
    'Tip: a demo password is a production incident waiting to happen.',
    'Tip: unsigned JSON state can be rewritten by anyone with DevTools.',
    'Tip: rate-limit auth endpoints before attackers do it for you.',
    'Tip: screenshot everything - evidence turns claims into findings.',
    'Tip: the best payload is the one the client never sees coming.',
]

BANNERS = [
    ('big-name',      'Big ASCII BUGS BUNNY + PENETRATION TESTING TEAM', banner_big_name),
    ('hoodie',        'Bunny in hoodie',                              lambda: yellow(BUNNY_HOODIE.strip('\n'))),
    ('terminal',      'Terminal logo screen (scanning/vulns/granted)', banner_terminal_screen),
    ('metasploit',    'Metasploit-style banner with counters',        banner_metasploit),
    ('small-bunny',   'Small bunny - "What\'s up, Doc?"',             banner_small_bunny),
]


def show_banner(index=None):
    """Print a banner. index is 1-based; None picks randomly."""
    if index is None:
        index = random.randint(1, len(BANNERS))
    _, desc, fn = BANNERS[index - 1]
    print(fn())
    print()
    print(yellow(random.choice(TIPS)))


def main(argv):
    global USE_COLOR
    if '--no-color' in argv:
        USE_COLOR = False
        argv = [a for a in argv if a != '--no-color']
    if '--all' in argv:
        for i in range(1, len(BANNERS) + 1):
            show_banner(i)
            print()
        return 0
    if '--list' in argv or '-l' in argv:
        for i, (key, desc, _) in enumerate(BANNERS, 1):
            print(f'  {i}. [{key}] {desc}')
        return 0
    idx = None
    if '-n' in argv:
        i = argv.index('-n')
        if i + 1 < len(argv):
            try:
                idx = int(argv[i + 1])
            except ValueError:
                print('invalid -n value', file=sys.stderr)
                return 2
    if idx is not None and not (1 <= idx <= len(BANNERS)):
        print(f'banner index out of range (1..{len(BANNERS)})', file=sys.stderr)
        return 2
    show_banner(idx)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
