<div align="center">

<img src="team-logo.png" width="120" alt="bugs bunny team"/>

# bugs bunny team

### authorized penetration testing & bug bounty engagement

**salla recycling platform — mobile web applications**

[![report](https://img.shields.io/badge/report-srt--2026--001-blue)]()
[![findings](https://img.shields.io/badge/findings-17-red)]()
[![critical](https://img.shields.io/badge/critical-6-critical)]()
[![status](https://img.shields.io/badge/status-delivered-success)]()

*engagement window: 18–29 october 2026 · classification: bug bounty submission*

</div>

---

## overview

this repository documents a complete, authorized security assessment of two client-facing applications in the salla recycling platform ecosystem:

| target | file | description |
|---|---|---|
| customer / courier app | `salla-app.html` | arabic-first (rtl) mobile-web build, ~127 kb single-file |
| merchant app | `salla-merchant-app.html` | merchant dashboard build, ~104 kb single-file |

all testing was conducted against **local, isolated copies** provided by the program owner. no production infrastructure was accessed.

### headline metrics

| severity | count |
|---|---|
| 🔴 critical | **6** |
| 🟠 high | **3** |
| 🟡 medium | **7** |
| ⚪ low | **1** |
| **total** | **17** |

> **bottom line:** the applications implement authentication, session management, wallet operations, and business logic entirely on the client. every trust boundary assumed by the design is attacker-controlled, resulting in direct paths to account takeover and financial fraud.

---

## engagement team

| name | role | focus area |
|---|---|---|
| **mostafa r. algezawy** | engagement lead / red team lead | scope, rules of engagement, oversight, sign-off |
| **shorouk mohamed hamdan** | mobile security analyst | masvs-storage / masvs-auth, otp & session flows |
| **mohamed farouk ahmed shafik** | application security analyst | static code review, authz logic, threat modeling |
| **amr ismail abdelazeem ismail** | penetration tester | dynamic exploitation, token forgery, poc development |
| **mohamed ahmed elsayed zahran** | qa / exploit validation + report | independent reproduction, evidence integrity, reporting |

---

## repository layout

```
├── README.md                  ← you are here
├── SALLA-PENTEST-REPORT.html  ← full technical report (17 findings)
├── PENTEST-REPORT.html        ← Arabic report edition
├── WORKPLAN.md / .html        ← 10-day engagement plan
├── TEAM.html                  ← team roster
├── TEAM-CHAT.html             ← engagement communication archive
│
├── pentest.js                 ← automated exploitation suite
├── verify.js                  ← regression verification script
├── PENTEST-TERMINAL.bat       ← interactive Windows terminal
├── banner.js                  ← CLI banner engine (Node)
├── bugsbunny_banner.py        ← CLI banner engine (Python)
│
├── salla-app.html             ← in-scope target copy (customer)
├── salla-merchant-app.html    ← in-scope target copy (merchant)
│
├── evidence/                  ← screenshots & storage dumps per finding
└── team-logo.png
```

---

## quick start

### prerequisites

- windows 10/11
- node.js ≥ 18
- google chrome **or** microsoft edge (preinstalled on windows)

dependencies are vendored — **no `npm install` required**.

### run the assessment

```bat
PENTEST-TERMINAL.bat          :: interactive menu (1–6)

node pentest.js full          :: complete suite (both apps)
node pentest.js customer      :: auth · OTP · wallet · storage
node pentest.js merchant      :: tokens · IDOR · DB tampering
node verify.js                :: re-verify exploit primitives
```

the runner binds a local http server on a random port, launches a headless browser instance, executes each attack module sequentially, and writes timestamped evidence into `evidence/`.

### utility commands

```bat
node banner.js                :: random banner + tip
node banner.js --list         :: enumerate banners
node banner.js --no-color     :: plain-text output
python bugsbunny_banner.py    :: Python equivalent
```

---

## findings matrix

| id | finding | severity | discovery | remediation |
|---|---|---|---|---|
| PT-01 | complete authentication bypass — hardcoded otp backdoor | 🔴 critical | static auth-flow review + dynamic otp submission | server-generated otp, short ttl, attempt throttling |
| PT-02 | session forgery — full account access without credentials | 🔴 critical | pre-load state injection (`logged:true`) | server-issued signed sessions with rotation |
| PT-03 | unlimited wallet forgery — direct financial theft | 🔴 critical | `avail/reserved/pending` key modification | server-authoritative ledger |
| PT-04 | cross-tenant account takeover via predictable tokens | 🔴 critical | forged `demo:a-st2` in fresh browser context | csprng tokens + server-side validation |
| PT-05 | full backend database exposed — plaintext credentials & pricing | 🔴 critical | `localStorage` dump (accounts, plaintext passwords, products) | zero-trust data layer; secrets never reach client |
| PT-06 | default credentials — pre-auth account compromise at scale | 🔴 critical | credential enumeration (`nakheel/12345678`) | forced rotation, argon2id hashing, no defaults |
| PT-07 | all business rules client-side — enforcement fully bypassable | 🟠 high | static review — all decisions in js | re-implement enforcement server-side |
| PT-08 | settlement fraud — self-declared wallet credits | 🟠 high | `declared` field abuse | server-verified settlement, caps, review queue |
| PT-09 | session token theft — bearer credentials in client storage | 🟠 high | storage inspection | `HttpOnly` + `Secure` + `SameSite` cookies |
| PT-10 | insecure direct object reference — cross-account data access | 🟠 high | cross-account token & object reuse | per-request server authorization |
| PT-11 | cleartext password storage — credential harvest at scale | 🟡 medium | storage dump — cleartext credentials | server-side hashing only |
| PT-12 | storage exhaustion dos via unbounded media uploads | 🟡 medium | quota exhaustion test | object storage + signed urls + size limits |
| PT-13 | supply-chain xss — unsigned third-party scripts | 🟡 medium | cdn tag review | `integrity` + `crossorigin` attributes |
| PT-14 | redemption code replay — double-spend fraud | 🟡 medium | pattern analysis | csprng codes, single-use, expiry |
| PT-15 | unlimited otp brute-force — zero rate limiting | ⚪ low | otp endpoint fuzzing | rate limits, backoff, lockout policy |
| PT-16 | unencrypted pii at rest — mass data exposure | 🟡 medium | storage dump pii review | data minimization + encryption at rest |
| PT-17 | password policy bypass — client-side enforcement only | 🟡 medium | policy bypass test | server-side policy enforcement |

each finding is documented with cvss vector, cwe mapping, reproduction steps, and screenshot evidence in `SALLA-PENTEST-REPORT.html`.

---

## evidence gallery

real screenshots captured during exploitation — before & after states:

<table>
<tr>
<td width="50%" align="center"><b>auth bypass — forged session</b><br><img src="evidence/09-user-auth-bypass-no-otp.png" width="220"/></td>
<td width="50%" align="center"><b>wallet forgery — 750k egp</b><br><img src="evidence/30-after-balance-forge.png" width="220"/></td>
</tr>
<tr>
<td width="50%" align="center"><b>cross-tenant ato — nile store</b><br><img src="evidence/36-after-ato-nile.png" width="220"/></td>
<td width="50%" align="center"><b>client-side db tamper — 0.01 egp</b><br><img src="evidence/37-after-db-tamper-price.png" width="220"/></td>
</tr>
<tr>
<td width="50%" align="center"><b>idor — foreign order visible</b><br><img src="evidence/32-after-idor-order.png" width="220"/></td>
<td width="50%" align="center"><b>otp brute-force attempts</b><br><img src="evidence/35-after-otp-brute.png" width="220"/></td>
</tr>
</table>

full archive (39 app screenshots + 48 api evidence shots + storage dumps) in [`evidence/`](evidence/).

---

## evidence archive

```
evidence/
├── 01–09   baseline flow          login → otp → home → tampered wallet → merchant → forged token
├── 10–19   extended coverage      wallet card · orders · qr redeem · profile · courier · otp brute
├── 20–29   merchant suite         forgot pw · dashboard · scan qr · history · branches · product form
├── 30–39   after-exploit results  balance forge · neg qty · idor order · pii · ato · db tamper · weak pw
├── api/    api evidence           24 findings × before/after postman-style request/response shots
├── user-app-localstorage-dump.json
└── merchant-localstorage-dump.json
```

---

## methodology

1. **reconnaissance** — target profiling, architecture inference from single-file builds
2. **static analysis** — full manual review of embedded javascript, storage schema, and auth flows
3. **threat modeling** — trust-boundary mapping across both applications
4. **dynamic exploitation** — scripted attacks via puppeteer-driven chrome/edge
5. **validation** — independent reproduction of every finding by qa
6. **reporting** — cvss/cwe scoring, remediation mapping, evidence packaging

frameworks: **owasp masvs / mstg**, owasp testing guide, ptes-aligned workflow.

---

## responsible disclosure

this assessment was **authorized** under the program's bug bounty terms. testing was confined to provided local copies. all findings were reported through coordinated disclosure. no real user data was accessed, modified, or exfiltrated.

<div align="center">

*bugs bunny team — we find what others miss.*

</div>
