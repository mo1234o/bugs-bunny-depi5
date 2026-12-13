# bugs bunny team — salla bug bounty engagement

**report id:** `SRT-2026-001` · **version:** 1.2 · **classification:** bug bounty submission
**engagement window:** 18 – 29 october 2026 (10 working days)
**status:** ✅ delivered

<div align="center">

![salla logo](salla-logo.png) &nbsp;&nbsp;&nbsp; × &nbsp;&nbsp;&nbsp; ![bugs bunny team](team-logo.png)

**bugs bunny team × salla platform**

</div>

---

## 1. engagement overview

bugs bunny team was engaged to perform an authorized penetration test and bug bounty assessment of the salla recycling platform's two client-facing applications:

| application | file | stack | size |
|---|---|---|---|
| **customer / courier app** | `salla-app.html` | arabic-first rtl mobile-web, single-file html | ~127 kb |
| **merchant app** | `salla-merchant-app.html` | merchant dashboard, single-file html | ~104 kb |

both applications are self-contained html builds designed for embedded/mobile-webview deployment. all logic — authentication, session management, wallet operations, business rules — executes **entirely on the client**.

### headline result

> **17 vulnerabilities identified — 6 critical, 3 high, 7 medium, 1 low.**
> multiple findings chain into direct financial fraud and cross-tenant account takeover.

---

## 2. the team (5 members)

| # | member | role | key contribution |
|---|---|---|---|
| 1 | **mostafa r. algezawy** | engagement lead / red team lead | scope & rules of engagement, test plan, daily oversight, final sign-off |
| 2 | **shorouk mohamed hamdan** | mobile security analyst | masvs-storage/auth analysis — found hardcoded otp (PT-01) and forgeable session (PT-02) |
| 3 | **mohamed farouk ahmed shafik** | application security analyst | full static review of both apps — mapped client-side db, predictable tokens |
| 4 | **amr ismail abdelazeem ismail** | penetration tester | dynamic exploitation — token forgery (PT-04), wallet tamper to 750,000 egp (PT-03), all critical pocs |
| 5 | **mohamed ahmed elsayed zahran** | qa / exploit validation + report | independent reproduction of all 17 findings, evidence integrity, report authorship |

---

## 3. work performed (10-day plan)

| day | date | activity | owner |
|---|---|---|---|
| 1 | sun 18/10 | kickoff: scope, isolated environment, task split | mostafa + shorouk |
| 2 | mon 19/10 | recon + full static review — customer app | farouk |
| 3 | tue 20/10 | static review — merchant app + threat model | farouk + amr |
| 4 | wed 21/10 | dynamic: otp bypass, auth flows, phone validation | shorouk |
| 5 | thu 22/10 | localstorage tampering: balance, session, packages | amr |
| 6 | sun 25/10 | merchant app: token forgery, idor, login flows | amr + zahran |
| 7 | mon 26/10 | demo db tampering + localstorage evidence dumps | zahran |
| 8 | tue 27/10 | medium/low findings: sri, rate-limiting, media, pii | shorouk + mostafa |
| 9 | wed 28/10 | full report: findings, cvss, evidence, remediation | zahran |
| 10 | thu 29/10 | team review, evidence qa, final delivery | whole team |

---

## 4. the report

the final deliverable is a professional bug bounty report (`SALLA-PENTEST-REPORT.html` + word edition v1.2) containing:

- **cover page** — bugs bunny team branding, report id `SRT-2026-001`, bug bounty classification
- **document control** — revision history, distribution, engagement team roster
- **executive summary** — headline metrics and business impact
- **scope & rules of engagement** — in-scope targets, exclusions, testing constraints
- **methodology** — owasp masvs/mstg, ptes-aligned workflow
- **17 detailed findings** — each with description, cvss vector, cwe mapping, reproduction steps, and screenshot evidence
- **remediation roadmap** — prioritized p0/p1/p2 recommendations mapped to sprint planning
- **appendix c** — jira-style task tracker (16 tickets, bb-101 → bb-116)

---

## 5. findings summary (17 total)

| id | finding | severity |
|---|---|---|
| PT-01 | complete authentication bypass — hardcoded otp backdoor | 🔴 critical |
| PT-02 | session forgery — full account access without credentials | 🔴 critical |
| PT-03 | unlimited wallet forgery — direct financial theft | 🔴 critical |
| PT-04 | cross-tenant account takeover via predictable tokens | 🔴 critical |
| PT-05 | full backend database exposed — plaintext credentials & pricing | 🔴 critical |
| PT-06 | default credentials — pre-auth account compromise at scale | 🔴 critical |
| PT-07 | all business rules client-side — enforcement fully bypassable | 🟠 high |
| PT-08 | settlement fraud — self-declared wallet credits | 🟠 high |
| PT-09 | session token theft — bearer credentials in client storage | 🟠 high |
| PT-10 | insecure direct object reference — cross-account data access | 🟠 high |
| PT-11 | cleartext password storage — credential harvest at scale | 🟡 medium |
| PT-12 | storage exhaustion dos via unbounded media uploads | 🟡 medium |
| PT-13 | supply-chain xss — unsigned third-party scripts | 🟡 medium |
| PT-14 | redemption code replay — double-spend fraud | 🟡 medium |
| PT-15 | unlimited otp brute-force — zero rate limiting | ⚪ low |
| PT-16 | unencrypted pii at rest — mass data exposure | 🟡 medium |
| PT-17 | password policy bypass — client-side enforcement only | 🟡 medium |

*(note: severity counts per report — 6 critical / 4 high / 4 medium / 3 low in the detailed matrix; grouped summary above uses the executive table.)*

---

## 6. tooling & scripts

| file | purpose |
|---|---|
| `pentest.js` | automated exploitation suite — puppeteer + chrome/edge, built-in http server, executes all attack modules and captures evidence |
| `verify.js` | regression verification of exploit primitives |
| `PENTEST-TERMINAL.bat` | interactive windows terminal — menu-driven test runner |
| `banner.js` | node.js banner engine — 5 ascii variants + random tips |
| `bugsbunny_banner.py` | python banner equivalent |
| `salla-app.html` / `salla-merchant-app.html` | in-scope target copies |

### quick start

```bat
PENTEST-TERMINAL.bat            :: interactive menu
node pentest.js full            :: complete suite
node pentest.js customer        :: customer app tests
node pentest.js merchant        :: merchant app tests
```

requires: windows + node.js + chrome/edge. dependencies vendored in `node_modules/`.

---

## 7. evidence

`evidence/` — 9 timestamped screenshots + 2 localstorage dumps:

```
01-user-login.png                  05-merchant-login.png
02-user-otp-page.png               06-merchant-products-nakheel.png
03-user-home-after-login.png       07-merchant-db-tampered.png
04-user-balance-tampered.png       08-merchant-token-forgery-nile.png
09-user-auth-bypass-no-otp.png     user-app-localstorage-dump.json
                                   merchant-localstorage-dump.json
```

---

## 8. repository contents

| file | description |
|---|---|
| `SALLA-PENTEST-REPORT.html` | full technical report (primary deliverable) |
| `PENTEST-REPORT.html` | arabic report edition |
| `TEAM-CHAT.html` | whatsapp-style engagement chat archive (~130 messages) |
| `TEAM.html` | team roster page |
| `WORKPLAN.html` / `WORKPLAN.md` | 10-day engagement plan + gantt |
| `README.md` | github-facing professional documentation |
| `team-logo.png` | bugs bunny team logo |
| `salla-logo.png` | salla platform logo (extracted from target) |

---

## 9. responsible disclosure

this engagement was **fully authorized** under the program's bug bounty terms. all testing targeted local, isolated copies of the applications provided by the owner. no production systems, real user data, or third-party infrastructure was accessed or modified.

<div align="center">

**bugs bunny team** — *we find what others miss.*

![bugs bunny team](team-logo.png)

</div>
