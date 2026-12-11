# Grok Business Intelligence Suite

An independent, AI-assisted portfolio prototype prepared for Christiana Cary, connecting technology, real estate, enterprise sales and AI evaluation. Not affiliated with or endorsed by Grok or xAI.

## What works today

| Module | Function | Synthetic example |
|---|---|---|
| Real Estate Intelligence | Median comparable price per square foot, indicative value, observed range and asking-price premium | $600,000 estimate from three demo comparables |
| Sales Intelligence | Weighted, transparent lead qualification and suggested next steps | Highest-priority demo lead: 93/100 |
| Business Research & Automation | Evidence register, coverage, conflicts, next actions | 1 of 3 claims marked verified by user |
| AI Agent Evaluation | Required/forbidden phrase regression tests | 2 of 3 sample responses pass |

These are deterministic workflows, not autonomous agents. No live MLS or CRM data, independent source verification, or automatic outreach. All examples are synthetic. Real estate results are not appraisals; lead scoring must be reviewed by a person; phrase matching is not a complete AI safety or factuality evaluation.

## Run locally (no installation)

Unzip the project and double-click `index.html`. Pick a module, edit its sample JSON, click **Run analysis**, and export the results. The **Copy Grok review prompt** button generates a grounded prompt for manual use in Grok. No API key or paid subscription is required for the local calculations. Availability and limits of the Grok website depend on the user's account.

## Optional live Grok integration

Python 3.10+ is required. Create an API key through the [developer console](https://console.x.ai/), and review [API pricing](https://docs.x.ai/developers/pricing) first. API access and billing depend on your account; do not assume it is free with a subscription. Use only synthetic or authorized nonconfidential data. Never put a key in a public repository.

Mac/Linux terminal:

```sh
read -s XAI_API_KEY
export XAI_API_KEY
python3 server.py
```

Windows PowerShell (Python installed):

```powershell
$secret = Read-Host 'xAI API key' -AsSecureString
$env:XAI_API_KEY = [System.Net.NetworkCredential]::new('', $secret).Password
python server.py
```

Open http://127.0.0.1:8765. Run a module, check the data-sharing consent box, and request a Grok review. The server uses the official Responses endpoint with model `grok-4.7` by default; set `XAI_MODEL` to another available model if needed. It binds only to localhost and does not serve credentials or other project files. Stop it with Ctrl+C. Live requests were not tested because no API key was supplied. The server requests `store: false`; check provider data handling terms before sending information. Do not deploy this development server publicly.

## Tests

With Node.js 22 installed:

```sh
node --test tests/engine.test.js
python3 -m py_compile server.py
```

11 automated analysis tests passed locally when packaged. Python syntax was checked. GitHub Actions runs these checks on pushes and pull requests if the workflow file is included.

## Publish on GitHub

1. Review this code and adjust the examples or scoring rubric to reflect your own ideas. Document your changes and any actual Grok experiments.
2. Go to https://github.com/new and name the repository `grok-business-intelligence-suite`. Set it to Public if you want to share it. Do not initialize it with a README if uploading the included one.
3. Upload the extracted repository contents, not the ZIP itself. Keep the `tests` and `.github/workflows` directory structure; if the browser upload does not include hidden files, add the workflow and `.gitignore` separately or use GitHub Desktop.
4. Optionally enable GitHub Pages in Settings → Pages → Deploy from a branch → main → / (root). The local analysis and prompt-copy features work on a static site; live API integration requires the separate local Python server.
5. Pin the repository on your GitHub profile and link it on X.

## Roadmap for Christiana

- Run Grok against at least three synthetic scenarios and add actual, dated results to a new `examples/grok-review-notes.md` file, clearly identifying model and test conditions.
- Add user-editable criteria for sales scoring and documented property adjustments.
- Add semantic evaluation and human-reviewed ground truth beyond literal phrase tests.
- Explore authorized CRM and public data integrations with consent and access controls.

This is an AI-assisted starter project. The applicant should review, understand, test, and contribute to it before describing it as her work. Do not claim live Grok results, customer adoption, production readiness or independent authorship that has not occurred.
