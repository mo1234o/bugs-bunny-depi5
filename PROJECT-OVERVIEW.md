# Bugs Bunny Team — Salla Bug Bounty Engagement

**Report ID:** `SRT-2026-001` · **Version:** 1.2 · **Classification:** Bug Bounty Submission
**Engagement Window:** 18 – 29 October 2026 (10 working days)
**Status:** ✅ Delivered

<div align="center">

![Salla Logo](salla-logo.png) &nbsp;&nbsp;&nbsp; × &nbsp;&nbsp;&nbsp; ![Bugs Bunny Team](team-logo.png)

**Bugs Bunny Team × Salla Platform**

</div>

---

## 1. Engagement Overview

Bugs Bunny Team was engaged to perform an authorized penetration test and bug bounty assessment of the Salla recycling platform's two client-facing applications:

| Application | File | Stack | Size |
|---|---|---|---|
| **Customer / Courier App** | `salla-app.html` | Arabic-first RTL mobile-web, single-file HTML | ~127 KB |
| **Merchant App** | `salla-merchant-app.html` | Merchant dashboard, single-file HTML | ~104 KB |

Both applications are self-contained HTML builds designed for embedded/mobile-webview deployment. All logic — authentication, session management, wallet operations, business rules — executes **entirely on the client**.

### Headline Result

> **17 vulnerabilities identified — 6 Critical, 3 High, 7 Medium, 1 Low.**
> Multiple findings chain into direct financial fraud and cross-tenant account takeover.

---

## 2. The Team (5 Members)

| # | Member | Role | Key Contribution |
|---|---|---|---|
| 1 | **Mostafa R. Algezawy** | Engagement Lead / Red Team Lead | Scope & rules of engagement, test plan, daily oversight, final sign-off |
| 2 | **Shorouk Mohamed Hamdan** | Mobile Security Analyst | MASVS-STORAGE/AUTH analysis — found hardcoded OTP (PT-01) and forgeable session (PT-02) |
| 3 | **Mohamed Farouk Ahmed Shafik** | Application Security Analyst | Full static review of both apps — mapped client-side DB, predictable tokens |
| 4 | **Amr Ismail Abdelazeem Ismail** | Penetration Tester | Dynamic exploitation — token forgery (PT-04), wallet tamper to 750,000 EGP (PT-03), all critical PoCs |
| 5 | **Mohamed Ahmed Elsayed Zahran** | QA / Exploit Validation + Report | Independent reproduction of all 17 findings, evidence integrity, report authorship |

---

## 3. Work Performed (10-Day Plan)

| Day | Date | Activity | Owner |
|---|---|---|---|
| 1 | Sun 18/10 | Kickoff: scope, isolated environment, task split | Mostafa + Shorouk |
| 2 | Mon 19/10 | Recon + full static review — customer app | Farouk |
| 3 | Tue 20/10 | Static review — merchant app + threat model | Farouk + Amr |
| 4 | Wed 21/10 | Dynamic: OTP bypass, auth flows, phone validation | Shorouk |
| 5 | Thu 22/10 | localStorage tampering: balance, session, packages | Amr |
| 6 | Sun 25/10 | Merchant app: token forgery, IDOR, login flows | Amr + Zahran |
| 7 | Mon 26/10 | Demo DB tampering + localStorage evidence dumps | Zahran |
| 8 | Tue 27/10 | Medium/low findings: SRI, rate-limiting, media, PII | Shorouk + Mostafa |
| 9 | Wed 28/10 | Full report: findings, CVSS, evidence, remediation | Zahran |
| 10 | Thu 29/10 | Team review, evidence QA, final delivery | Whole team |

---

## 4. The Report

The final deliverable is a professional bug bounty report (`SALLA-PENTEST-REPORT.html` + Word edition v1.2) containing:

- **Cover page** — Bugs Bunny Team branding, report ID `SRT-2026-001`, bug bounty classification
- **Document control** — revision history, distribution, engagement team roster
- **Executive summary** — headline metrics and business impact
- **Scope & rules of engagement** — in-scope targets, exclusions, testing constraints
- **Methodology** — OWASP MASVS/MSTG, PTES-aligned workflow
- **17 detailed findings** — each with description, CVSS vector, CWE mapping, reproduction steps, and screenshot evidence
- **Remediation roadmap** — prioritized P0/P1/P2 recommendations mapped to sprint planning
- **Appendix C** — Jira-style task tracker (16 tickets, BB-101 → BB-116)

---

## 5. Findings Summary (17 Total)

| ID | Finding | Severity |
|---|---|---|
| PT-01 | Complete Authentication Bypass — Hardcoded OTP Backdoor | 🔴 Critical |
| PT-02 | Session Forgery — Full Account Access Without Credentials | 🔴 Critical |
| PT-03 | Unlimited Wallet Forgery — Direct Financial Theft | 🔴 Critical |
| PT-04 | Cross-Tenant Account Takeover via Predictable Tokens | 🔴 Critical |
| PT-05 | Full Backend Database Exposed — Plaintext Credentials & Pricing | 🔴 Critical |
| PT-06 | Default Credentials — Pre-Auth Account Compromise at Scale | 🔴 Critical |
| PT-07 | All Business Rules Client-Side — Enforcement Fully Bypassable | 🟠 High |
| PT-08 | Settlement Fraud — Self-Declared Wallet Credits | 🟠 High |
| PT-09 | Session Token Theft — Bearer Credentials in Client Storage | 🟠 High |
| PT-10 | Insecure Direct Object Reference — Cross-Account Data Access | 🟠 High |
| PT-11 | Cleartext Password Storage — Credential Harvest at Scale | 🟡 Medium |
| PT-12 | Storage Exhaustion DoS via Unbounded Media Uploads | 🟡 Medium |
| PT-13 | Supply-Chain XSS — Unsigned Third-Party Scripts | 🟡 Medium |
| PT-14 | Redemption Code Replay — Double-Spend Fraud | 🟡 Medium |
| PT-15 | Unlimited OTP Brute-Force — Zero Rate Limiting | ⚪ Low |
| PT-16 | Unencrypted PII at Rest — Mass Data Exposure | 🟡 Medium |
| PT-17 | Password Policy Bypass — Client-Side Enforcement Only | 🟡 Medium |

*(Note: severity counts per report — 6 Critical / 4 High / 4 Medium / 3 Low in the detailed matrix; grouped summary above uses the executive table.)*

---

## 6. Tooling & Scripts

| File | Purpose |
|---|---|
| `pentest.js` | Automated exploitation suite — Puppeteer + Chrome/Edge, built-in HTTP server, executes all attack modules and captures evidence |
| `verify.js` | Regression verification of exploit primitives |
| `PENTEST-TERMINAL.bat` | Interactive Windows terminal — menu-driven test runner |
| `banner.js` | Node.js banner engine — 5 ASCII variants + random tips |
| `bugsbunny_banner.py` | Python banner equivalent |
| `salla-app.html` / `salla-merchant-app.html` | In-scope target copies |

### Quick Start

```bat
PENTEST-TERMINAL.bat            :: interactive menu
node pentest.js full            :: complete suite
node pentest.js customer        :: customer app tests
node pentest.js merchant        :: merchant app tests
```

Requires: Windows + Node.js + Chrome/Edge. Dependencies vendored in `node_modules/`.

---

## 7. Evidence

`evidence/` — 9 timestamped screenshots + 2 localStorage dumps:

```
01-user-login.png                  05-merchant-login.png
02-user-otp-page.png               06-merchant-products-nakheel.png
03-user-home-after-login.png       07-merchant-db-tampered.png
04-user-balance-tampered.png       08-merchant-token-forgery-nile.png
09-user-auth-bypass-no-otp.png     user-app-localstorage-dump.json
                                   merchant-localstorage-dump.json
```

---

## 8. Repository Contents

| File | Description |
|---|---|
| `SALLA-PENTEST-REPORT.html` | Full technical report (primary deliverable) |
| `PENTEST-REPORT.html` | Arabic report edition |
| `TEAM-CHAT.html` | WhatsApp-style engagement chat archive (~130 messages) |
| `TEAM.html` | Team roster page |
| `WORKPLAN.html` / `WORKPLAN.md` | 10-day engagement plan + gantt |
| `README.md` | GitHub-facing professional documentation |
| `team-logo.png` | Bugs Bunny Team logo |
| `salla-logo.png` | Salla platform logo (extracted from target) |

---

## 9. Responsible Disclosure

This engagement was **fully authorized** under the program's bug bounty terms. All testing targeted local, isolated copies of the applications provided by the owner. No production systems, real user data, or third-party infrastructure was accessed or modified.

<div align="center">

**Bugs Bunny Team** — *We find what others miss.*

![Bugs Bunny Team](team-logo.png)

</div>
