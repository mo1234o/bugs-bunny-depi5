<div align="center">

<img src="team-logo.png" width="120" alt="Bugs Bunny Team"/>

# Bugs Bunny Team

### Authorized Penetration Testing & Bug Bounty Engagement

**Salla Recycling Platform — Mobile Web Applications**

[![Report](https://img.shields.io/badge/Report-SRT--2026--001-blue)]()
[![Findings](https://img.shields.io/badge/Findings-17-red)]()
[![Critical](https://img.shields.io/badge/Critical-6-critical)]()
[![Status](https://img.shields.io/badge/Status-Delivered-success)]()

*Engagement window: 18–29 October 2026 · Classification: Bug Bounty Submission*

</div>

---

## Overview

This repository documents a complete, authorized security assessment of two client-facing applications in the Salla recycling platform ecosystem:

| Target | File | Description |
|---|---|---|
| Customer / Courier App | `salla-app.html` | Arabic-first (RTL) mobile-web build, ~127 KB single-file |
| Merchant App | `salla-merchant-app.html` | Merchant dashboard build, ~104 KB single-file |

All testing was conducted against **local, isolated copies** provided by the program owner. No production infrastructure was accessed.

### Headline Metrics

| Severity | Count |
|---|---|
| 🔴 Critical | **6** |
| 🟠 High | **3** |
| 🟡 Medium | **7** |
| ⚪ Low | **1** |
| **Total** | **17** |

> **Bottom line:** the applications implement authentication, session management, wallet operations, and business logic entirely on the client. Every trust boundary assumed by the design is attacker-controlled, resulting in direct paths to account takeover and financial fraud.

---

## Engagement Team

| Name | Role | Focus Area |
|---|---|---|
| **Mostafa R. Algezawy** | Engagement Lead / Red Team Lead | Scope, rules of engagement, oversight, sign-off |
| **Shorouk Mohamed Hamdan** | Mobile Security Analyst | MASVS-STORAGE / MASVS-AUTH, OTP & session flows |
| **Mohamed Farouk Ahmed Shafik** | Application Security Analyst | Static code review, authZ logic, threat modeling |
| **Amr Ismail Abdelazeem Ismail** | Penetration Tester | Dynamic exploitation, token forgery, PoC development |
| **Mohamed Ahmed Elsayed Zahran** | QA / Exploit Validation + Report | Independent reproduction, evidence integrity, reporting |

---

## Repository Layout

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

## Quick Start

### Prerequisites

- Windows 10/11
- Node.js ≥ 18
- Google Chrome **or** Microsoft Edge (preinstalled on Windows)

Dependencies are vendored — **no `npm install` required**.

### Run the Assessment

```bat
PENTEST-TERMINAL.bat          :: interactive menu (1–6)

node pentest.js full          :: complete suite (both apps)
node pentest.js customer      :: auth · OTP · wallet · storage
node pentest.js merchant      :: tokens · IDOR · DB tampering
node verify.js                :: re-verify exploit primitives
```

The runner binds a local HTTP server on a random port, launches a headless browser instance, executes each attack module sequentially, and writes timestamped evidence into `evidence/`.

### Utility Commands

```bat
node banner.js                :: random banner + tip
node banner.js --list         :: enumerate banners
node banner.js --no-color     :: plain-text output
python bugsbunny_banner.py    :: Python equivalent
```

---

## Findings Matrix

| ID | Finding | Severity | Discovery | Remediation |
|---|---|---|---|---|
| PT-01 | Complete Authentication Bypass — Hardcoded OTP Backdoor | 🔴 Critical | Static auth-flow review + dynamic OTP submission | Server-generated OTP, short TTL, attempt throttling |
| PT-02 | Session Forgery — Full Account Access Without Credentials | 🔴 Critical | Pre-load state injection (`logged:true`) | Server-issued signed sessions with rotation |
| PT-03 | Unlimited Wallet Forgery — Direct Financial Theft | 🔴 Critical | `avail/reserved/pending` key modification | Server-authoritative ledger |
| PT-04 | Cross-Tenant Account Takeover via Predictable Tokens | 🔴 Critical | Forged `demo:a-st2` in fresh browser context | CSPRNG tokens + server-side validation |
| PT-05 | Full Backend Database Exposed — Plaintext Credentials & Pricing | 🔴 Critical | `localStorage` dump (accounts, plaintext passwords, products) | Zero-trust data layer; secrets never reach client |
| PT-06 | Default Credentials — Pre-Auth Account Compromise at Scale | 🔴 Critical | Credential enumeration (`nakheel/12345678`) | Forced rotation, Argon2id hashing, no defaults |
| PT-07 | All Business Rules Client-Side — Enforcement Fully Bypassable | 🟠 High | Static review — all decisions in JS | Re-implement enforcement server-side |
| PT-08 | Settlement Fraud — Self-Declared Wallet Credits | 🟠 High | `declared` field abuse | Server-verified settlement, caps, review queue |
| PT-09 | Session Token Theft — Bearer Credentials in Client Storage | 🟠 High | Storage inspection | `HttpOnly` + `Secure` + `SameSite` cookies |
| PT-10 | Insecure Direct Object Reference — Cross-Account Data Access | 🟠 High | Cross-account token & object reuse | Per-request server authorization |
| PT-11 | Cleartext Password Storage — Credential Harvest at Scale | 🟡 Medium | Storage dump — cleartext credentials | Server-side hashing only |
| PT-12 | Storage Exhaustion DoS via Unbounded Media Uploads | 🟡 Medium | Quota exhaustion test | Object storage + signed URLs + size limits |
| PT-13 | Supply-Chain XSS — Unsigned Third-Party Scripts | 🟡 Medium | CDN tag review | `integrity` + `crossorigin` attributes |
| PT-14 | Redemption Code Replay — Double-Spend Fraud | 🟡 Medium | Pattern analysis | CSPRNG codes, single-use, expiry |
| PT-15 | Unlimited OTP Brute-Force — Zero Rate Limiting | ⚪ Low | OTP endpoint fuzzing | Rate limits, backoff, lockout policy |
| PT-16 | Unencrypted PII at Rest — Mass Data Exposure | 🟡 Medium | Storage dump PII review | Data minimization + encryption at rest |
| PT-17 | Password Policy Bypass — Client-Side Enforcement Only | 🟡 Medium | Policy bypass test | Server-side policy enforcement |

Each finding is documented with CVSS vector, CWE mapping, reproduction steps, and screenshot evidence in `SALLA-PENTEST-REPORT.html`.

---

## Evidence Archive

```
evidence/
├── 01-user-login.png                  05-merchant-login.png
├── 02-user-otp-page.png               06-merchant-products-nakheel.png
├── 03-user-home-after-login.png       07-merchant-db-tampered.png
├── 04-user-balance-tampered.png       08-merchant-token-forgery-nile.png
└── 09-user-auth-bypass-no-otp.png
├── user-app-localstorage-dump.json
└── merchant-localstorage-dump.json
```

---

## Methodology

1. **Reconnaissance** — target profiling, architecture inference from single-file builds
2. **Static analysis** — full manual review of embedded JavaScript, storage schema, and auth flows
3. **Threat modeling** — trust-boundary mapping across both applications
4. **Dynamic exploitation** — scripted attacks via Puppeteer-driven Chrome/Edge
5. **Validation** — independent reproduction of every finding by QA
6. **Reporting** — CVSS/CWE scoring, remediation mapping, evidence packaging

Frameworks: **OWASP MASVS / MSTG**, OWASP Testing Guide, PTES-aligned workflow.

---

## Responsible Disclosure

This assessment was **authorized** under the program's bug bounty terms. Testing was confined to provided local copies. All findings were reported through coordinated disclosure. No real user data was accessed, modified, or exfiltrated.

<div align="center">

*Bugs Bunny Team — we find what others miss.*

</div>
