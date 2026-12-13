# Pre-submission checklist

## Content

- [x] A GitHub-ready repository entry point (`README.md`).
- [x] Project framing, method, data, and paper identity.
- [x] Initial claim ledger, source metadata, and adversarial-review artifacts.
- [x] Reproduction code, patch, row-level CSV, result summary, and rerun commands.
- [x] Evidence-based erratum and code map.
- [x] Short reflection (`REFLECTION.md`, 717 words).
- [x] Citations and meaningful-AI-use disclosure.

## Complete before publishing

- [ ] Replace the provenance-gap note in `AI-USE.md` with an exported Claude Code transcript or exact prompt log, if available.
- [ ] Confirm that the descriptions of your own AI use are complete and accurate; add dates and tool versions if you have them.
- [ ] If Audrey's ChatGPT workflow is available, add a clearly labeled comparison table. Do not describe a comparison that was not performed.
- [ ] Review the upstream repository's license and data-sharing terms before making this repository public. Cite the upstream project and preserve attribution.
- [ ] Run both commands in `README.md` once from a fresh terminal and compare the output with the documented expectations.
- [ ] Create a GitHub repository, add it as the `origin` remote, commit the files, push, and submit its URL together with `REFLECTION.md`.

## Commands for publishing

Run these only after you create an empty GitHub repository and substitute its URL:

```sh
cd /Users/dai/Downloads/transfer-kit
git add .
git commit -m "Document claim-ledger reproduction"
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
```

These commands publish the folder. They are intentionally not run by this project setup process.
