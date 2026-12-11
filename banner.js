// banner.js: generator beta3 banners beta3 Bugs Bunny Penetration Testing Team (Node)
// Est5dam: node banner.js [-n 1..5] [--list] [--all] [--tip] [--no-color]
// API:     const b = require('./banner.js'); b.show_banner();

'use strict';

const BIG_NAME = [
'======================================================================',
'####  #   #  ####  ####       ####  #   # #   # #   # #   # ',
'#   # #   # #     #           #   # #   # ##  # ##  #  # #  ',
'####  #   # #  ##  ###        ####  #   # # # # # # #   #   ',
'#   # #   # #   #     #       #   # #   # #  ## #  ##   #   ',
'####   ###   #### ####        ####   ###  #   # #   #   #   ',
'',
'####  ##### #   # ##### ##### ####   ###  ##### #####  ###  #   #       ##### #####  #### ##### ##### #   #  ####       ##### #####  ###  #   # ',
'#   # #     ##  # #       #   #   # #   #   #     #   #   # ##  #         #   #     #       #     #   ##  # #             #   #     #   # ## ## ',
'####  ####  # # # ####    #   ####  #####   #     #   #   # # # #         #   ####   ###    #     #   # # # #  ##         #   ####  ##### # # # ',
'#     #     #  ## #       #   #  #  #   #   #     #   #   # #  ##         #   #         #   #     #   #  ## #   #         #   #     #   # #   # ',
'#     ##### #   # #####   #   #   # #   #   #   #####  ###  #   #         #   ##### ####    #   ##### #   #  ####         #   ##### #   # #   # ',
'======================================================================',
];

const HOODIE = [
'                    __  __',
'                   /  \\/  \\',
'                  | ()  () |',
'                  |   \\/   |',
'                   \\  ||  /',
"                 .-''  ''-.",
'                /  _    _  \\',
'               |  | |  | |  |',
'               |  |_|  |_|  |',
'                \\   ___   /',
"                 '-.____.-'",
'            .-"""-.        .-"""-.',
'           /  .-"""-.    .-"""-.  \\',
'          |  /  o o  \\  /  o o  \\  |',
'          | |   \\_/   ||   \\_/   | |',
'           \\ \\       /  \\       / /',
"            \\ '-...-'    '-...-'",
"             '-.____._______.-'",
'               |  |  |  |',
'            ___|__|__|__|___',
'           /                 \\',
'          |    BUGS BUNNY     |',
'          |  PENETRATION TEAM |',
'           \\_________________/',
];

const SMALL_BUNNY = [
"        (\\   /",
"         )_( )",
"        (      )",
"       (        )",
"      (  What's up, Doc?  )",
"       (______________)",
];

const TIPS = [
'Tip: enumerate first, exploit second - recon beats luck.',
'Tip: never trust client-side validation; the server is the only truth.',
'Tip: localStorage is not a vault - tokens there are already lost.',
"Tip: hardcoded secrets ship to every user; rotate, don't embed.",
'Tip: predictable IDs are enumerable IDs - use unguessable tokens.',
'Tip: a demo password is a production incident waiting to happen.',
'Tip: unsigned JSON state can be rewritten by anyone with DevTools.',
'Tip: rate-limit auth endpoints before attackers do it for you.',
'Tip: screenshot everything - evidence turns claims into findings.',
'Tip: the best payload is the one the client never sees coming.',
];

let USE_COLOR = !process.argv.includes('--no-color') && !process.env.NO_COLOR;
const C = {
  green:  s => USE_COLOR ? `\x1b[32m${s}\x1b[0m` : s,
  cyan:   s => USE_COLOR ? `\x1b[36m${s}\x1b[0m` : s,
  yellow: s => USE_COLOR ? `\x1b[33m${s}\x1b[0m` : s,
  bold:   s => USE_COLOR ? `\x1b[1m${s}\x1b[0m` : s,
};

function terminalScreen() {
  return [
    '='.repeat(64),
    '   [ BUGS BUNNY SECURITY TERMINAL ]',
    '='.repeat(64),
    '',
    '   [ scanning..            .......... OK ]',
    '   [ vulnerabilities      .......... 17 ]',
    '   [ exploit found        .......... YES ]',
    '   [ access granted       .......... ROOT ]',
    '',
    '='.repeat(64),
    '   Bugs Bunny Penetration Testing Team',
    '='.repeat(64),
  ];
}

function metasploit() {
  const exploits = 1200 + Math.floor(Math.random() * 3600);
  const scanners = 300 + Math.floor(Math.random() * 600);
  const payloads = 800 + Math.floor(Math.random() * 1700);
  const ver = `1.${Math.floor(Math.random()*10)}.${Math.floor(Math.random()*10)}`;
  const head = `=[ bugsbunny v${ver} ]`;
  return [
    '='.repeat(64),
    head + '='.repeat(64 - head.length),
    '   Bugs Bunny Penetration Testing Team',
    '='.repeat(64),
    `   exploits : ${exploits}`,
    `   scanners : ${scanners}`,
    `   payloads : ${payloads}`,
    `   uptime   : ${Math.floor(Math.random()*72)}h ${Math.floor(Math.random()*60)}m`,
    '='.repeat(64),
  ];
}

const BANNERS = [
  { key: 'big-name',    desc: 'Big ASCII BUGS BUNNY + PENETRATION TESTING TEAM', fn: () => BIG_NAME.map(l => C.green(l)) },
  { key: 'hoodie',      desc: 'Bunny in hoodie',                              fn: () => HOODIE.map(l => C.yellow(l)) },
  { key: 'terminal',    desc: 'Terminal logo screen (scanning/vulns/granted)', fn: terminalScreen },
  { key: 'metasploit',  desc: 'Metasploit-style banner with counters',        fn: metasploit },
  { key: 'small-bunny', desc: "Small bunny - What's up, Doc?",               fn: () => [...SMALL_BUNNY.map(l => C.yellow(l)), '', C.green("   What's up, Doc?")] },
];

function randomTip() { return C.yellow(TIPS[Math.floor(Math.random() * TIPS.length)]); }

function show_banner(index) {
  const i = (index == null) ? Math.floor(Math.random() * BANNERS.length) : index - 1;
  if (i < 0 || i >= BANNERS.length) { console.error(`banner index out of range (1..${BANNERS.length})`); return 2; }
  BANNERS[i].fn().forEach(l => console.log(l));
  console.log();
  console.log(randomTip());
  return 0;
}

function main(argv) {
  if (argv.includes('--tip')) {
    console.log(randomTip());
    return 0;
  }
  if (argv.includes('--all')) {
    BANNERS.forEach((b, i) => { show_banner(i + 1); console.log(); });
    return 0;
  }
  if (argv.includes('--list') || argv.includes('-l')) {
    BANNERS.forEach((b, i) => console.log(`  ${i + 1}. [${b.key}] ${b.desc}`));
    return 0;
  }
  let idx = null;
  const ni = argv.indexOf('-n');
  if (ni !== -1 && ni + 1 < argv.length) {
    idx = parseInt(argv[ni + 1], 10);
    if (Number.isNaN(idx)) { console.error('invalid -n value'); return 2; }
  }
  return show_banner(idx);
}

if (require.main === module) {
  process.exit(main(process.argv.slice(2)));
}

module.exports = { show_banner, randomTip, BANNERS, BIG_NAME, HOODIE, SMALL_BUNNY, TIPS };
