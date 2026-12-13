# Pre-submission checklist

## Content

- [x] The repository has a `README.md` entry point.
- [x] The repository identifies the project, method, data, and paper.
- [x] The repository contains the initial ledger, source metadata, and adversarial-review files.
- [x] The repository contains reproduction code, a patch, a row-level CSV, a result summary, and rerun commands.
- [x] The repository contains an evidence-based erratum and code map.
- [x] `REFLECTION.md` has 717 words.
- [x] The repository contains citations and an AI-use disclosure.

## Complete before publishing

- [ ] Replace the provenance-gap note in `AI-USE.md` if you have a Claude Code transcript or prompt log.
- [ ] Check that your AI-use description is complete and accurate. Add dates and tool versions when you have them.
- [ ] Add a comparison table when Audrey's workflow is available. Do not describe a comparison that you did not do.
- [ ] Check the upstream code license and data-sharing terms before you make this repository public. Cite the upstream project and preserve attribution.
- [ ] Run both commands in `mia/README.md` from a fresh terminal. Compare the output with the documented expectations.
- [x] Create the GitHub repository and push the current branches.

## Publishing updates

Use this sequence to publish a later update:

```sh
cd /Users/dai/Downloads/transfer-kit
git switch mia
git pull
git add mia
git commit -m "Describe the update"
git push
```

Use the `audrey` branch for Audrey's work. Use `main` only for shared documentation and the final comparison.
