#Day 1 — Skills audit + setup (Tue Dec 1, 2026)

From the December automation and AI study plan delivered Nov 30, 2026.
Timebox: about 2 hours. Default track: Playwright + TypeScript for UI automation,
Python for AI/API work. If Java is your stronger language, the Playwright days
(Dec 2–3, 6, 8–9, 13) swap to Selenium/Java — the structure stays the same.

## 1. Skills audit (about 30 min)

Rate each area honestly — 0 = never used, 1 = seen it / basic, 2 = used it at work,
3 = confident / could teach it. The point is to find the gaps, not to score high.

| Area | Rating (0–3) | Notes / examples from your work |
|---|---|---|
| Manual QA & test design (test cases, edge cases, bug reports) | | | 3
| QA leadership (test strategy, leading testers, release decisions) | | |3
| Retail / POS testing (your specialty — device, payment, checkout flows) | | |3
| Device / hardware testing | | |3
| Python | | |1
| TypeScript / JavaScript | | |0
| Java | | |0
| Playwright | | |0
| Selenium | | |1
| API testing (GET/POST, status codes, response validation) | | |2
| SQL / test data | | |2
| Git (commits, branches, pull requests) | | |1
| CI/CD (GitHub Actions or similar) | | |1
| Docker basics | | |0
| AI / LLM basics (prompts, tokens, hallucination) | | |1
| Using AI to draft test cases / test data | |1 

**Finish with two lines:**
- My strongest programming language is: ______________ (this locks the track for Dec 2)
- My biggest gap I want December to fix: __Automation____________

## 2. Tool setup (about 45 min)

Install / check each one, then tick it off. Verify in a terminal:

- [ ] Node.js — `node --version` (need v18 or newer) and `npm --version`
- [ ] Python — `python3 --version` (need 3.10 or newer) and `pip3 --version`
- [ ] Git — `git --version`, and `git config --global user.name` / `user.email` set
- [ ] VS Code — `code --version`
- [ ] GitHub account signed in (in browser and, if installed, GitHub Desktop / `gh`)

If something is already installed, just verify it and move on — don't reinstall.

## 3. Create the portfolio repo (about 30 min)

- [ ] On GitHub, create a new public repo named `qa-automation-portfolio`
- [ ] Clone it locally: `git clone <your repo URL>`
- [ ] Add a short README: one paragraph on what the repo is for (your December
automation + AI portfolio, building toward QA Lead / SDET roles in Jan 2027)
- [ ] Add a `dec-01-skills-audit.md` file with your audit table from section 1
- [ ] Commit and push: `git add .`, `git commit -m "Day 1: skills audit and repo setup"`,
`git push`

## Done when

- [ ] Audit filled in, strongest language chosen
- [ ] Node, Python, Git, VS Code all verified
- [ ] `qa-automation-portfolio` repo exists on GitHub with a README and the audit file pushed

Tomorrow (Wed Dec 2): Playwright basics — locators, clicks, fills, assertions;
automate a login page end to end (or Selenium/Java if that's your track).
