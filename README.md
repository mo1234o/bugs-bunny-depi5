# depi-r5 — Salla Bug Bounty Engagement

**Bugs Bunny Team** · Bug Bounty Report `SRT-2026-001` · Engagement window: 18–29 Oct 2026

Authorized security assessment of the Salla recycling platform's two client-facing applications. All testing was performed against local, isolated copies of the targets provided by the program owner. No production systems were touched.

---

## Executive Summary

| Metric | Value |
|---|---|
| Findings | **17** (PT-01 → PT-17) |
| Critical | 6 |
| High | 3 |
| Medium | 7 |
| Low | 1 |
| Apps assessed | 2 (`salla-app.html`, `salla-merchant-app.html`) |
| Methodology | OWASP MASVS / MSTG, manual static + dynamic analysis |

The engagement identified systemic client-side trust failures: hardcoded OTP, forgeable session state, unsigned wallet balances, predictable session tokens enabling cross-tenant account takeover, and a fully client-side business logic layer. Several findings chain into direct financial fraud.

---

## Repository Structure

```
pentest-demo/
├── PENTEST-TERMINAL.bat      # Interactive pentest terminal (Windows)
├── pentest.js                # Automated test suite (Puppeteer + Chrome/Edge)
├── verify.js                 # Quick verification script
├── banner.js                 # CLI banner generator (5 variants + tips)
├── bugsbunny_banner.py       # Python banner equivalent
├── package.json              # Dependencies: puppeteer-core, ws
├── salla-app.html            # Target 1 — Customer/Courier app (in-scope copy)
├── salla-merchant-app.html   # Target 2 — Merchant app (in-scope copy)
├── evidence/                 # Screenshots + localStorage dumps per finding
├── SALLA-PENTEST-REPORT.html # Full professional report
├── PENTEST-REPORT.html       # Arabic report edition
├── TEAM-CHAT.html            # Engagement team chat archive
├── TEAM.html                 # Team roster
├── WORKPLAN.html / .md       # 10-day engagement plan
└── team-logo.png             # Team branding
```

---

## Quick Start

### Requirements

- Windows 10/11
- Node.js ≥ 18
- Google Chrome **or** Microsoft Edge (Edge is preinstalled on Windows)

Dependencies are vendored in `node_modules/` — no `npm install` required.

### Run the test suite

```bat
:: Interactive menu (recommended)
PENTEST-TERMINAL.bat

:: Or directly via Node
node pentest.js full        :: customer + merchant suites
node pentest.js customer    :: auth / OTP / wallet / storage
node pentest.js merchant    :: tokens / IDOR / DB tamper
```

The runner starts a local HTTP server on a random port, launches a headless browser, executes the attack modules, and writes timestamped screenshots + state dumps into `evidence/`.

### Banner utilities

```bat
node banner.js              :: random banner + tip
node banner.js -n 4         :: banner #4 (metasploit-style counters)
node banner.js --list       :: list all banners
node banner.js --no-color   :: plain output
python bugsbunny_banner.py  :: Python equivalent
```

---

## Test Scripts

| Script | Purpose |
|---|---|
| `pentest.js` | Core automation. Serves the target HTML files over HTTP, drives Chrome/Edge via Puppeteer, and executes attack modules: OTP brute-force candidates, forged `localStorage` sessions, wallet balance injection, merchant token forgery, client-side DB tampering, and auth-bypass flows. Emits `[module]` / `[VULN]` / `[shot]` log lines and captures evidence per module. |
| `verify.js` | Lightweight re-check of the key exploit primitives (OTP acceptance, storage tamper, token forgery) for regression testing after remediation. |
| `banner.js` | Terminal banner engine — 5 ASCII variants (team logo, hoodie bunny, scan screen, metasploit counters, "What's up, Doc?") plus randomized tips. |
| `bugsbunny_banner.py` | Python port of the banner engine for non-Node environments. |

---

## Findings Overview

| ID | Finding | Severity | Discovery Method | Remediation |
|---|---|---|---|---|
| PT-01 | Hardcoded OTP `123456` bypasses authentication | Critical | Static review of auth flow; dynamic OTP submission | Server-side OTP generation, short TTL, attempt throttling |
| PT-02 | Auth state forgeable via `localStorage` | Critical | Injected `logged:true` state before page load | Server-issued signed session tokens (JWT + rotation) |
| PT-03 | Wallet balance tamperable via unsigned state | Critical | Modified `avail/reserved/pending` keys in storage | Server-authoritative ledger; client displays only |
| PT-04 | Predictable session tokens → cross-tenant ATO | Critical | Forged `demo:a-st2` token in fresh context | Cryptographically random tokens, server-side validation |
| PT-05 | Entire backend dataset client-side (prices, passwords, redemptions) | Critical | `localStorage` dump analysis | Move all data server-side; never ship credentials |
| PT-06 | Default credentials on every account/branch | Critical | Credential enumeration (`nakheel/12345678`) | Forced password change, Argon2id hashing, no defaults |
| PT-07 | Entire business logic executed client-side | High | Static review — all decisions in JS | Re-implement rules server-side |
| PT-08 | Courier settlement credits wallet on self-declared amount | High | Business-logic abuse of `declared` field | Server-verified settlement with caps + review queue |
| PT-09 | Session bearer token stored in `localStorage` | High | Storage inspection | HttpOnly + Secure + SameSite cookies |
| PT-10 | Authorization enforced only in client code (IDOR) | High | Cross-account token/object reuse | Server-side authorization checks on every request |
| PT-11 | Plaintext password storage | Medium | `localStorage` dump — cleartext creds | Hash server-side; never persist passwords |
| PT-12 | Unbounded base64 media in `localStorage` | Medium | Storage quota exhaustion test | Object storage + signed URLs, size limits |
| PT-13 | Third-party scripts without SRI | Medium | CDN script tag review | Add `integrity` + `crossorigin` attributes |
| PT-14 | Predictable, replayable redemption codes | Medium | Code pattern analysis | CSPRNG codes, single-use, expiry |
| PT-15 | No rate limiting or account lockout | Low | OTP endpoint fuzzing | Rate limit + exponential backoff + lockout |
| PT-16 | Sensitive PII persisted unencrypted on-device | Medium | Storage dump PII review | Minimize storage, encrypt at rest |
| PT-17 | Password policy enforced client-side only | Medium | Policy bypass test | Enforce policy server-side |

Full technical detail — CVSS vectors, CWE mappings, reproduction steps, and evidence — is in `SALLA-PENTEST-REPORT.html` and the Word edition delivered to the program.

---

## Evidence

`evidence/` contains timestamped screenshots for every finding plus raw `localStorage` dumps (`user-app-localstorage-dump.json`, `merchant-localstorage-dump.json`) captured during exploitation.

---

## Team

**Bugs Bunny Team** — 5 members

| Member | Role |
|---|---|
| Mostafa R. Algezawy | Engagement Lead / Red Team Lead |
| Shorouk Mohamed Hamdan | Mobile Security Analyst |
| Mohamed Farouk Ahmed Shafik | Application Security Analyst |
| Amr Ismail Abdelazeem Ismail | Penetration Tester |
| Mohamed Ahmed Elsayed Zahran | QA / Exploit Validation + Report |

See `TEAM.html` for full roster and `WORKPLAN.md` for the 10-day engagement plan.

---

## Disclaimer

This repository documents an **authorized** bug bounty engagement. All targets are local in-scope copies provided for assessment. Findings are reported responsibly through the program's coordinated disclosure process. No real user data was accessed or exfiltrated.

![Bugs Bunny Team](team-logo.png)
