# Meaningful AI-use disclosure

This file records meaningful AI involvement in the project and separates AI output from checks performed against the paper, code, and saved results.

## Tools and roles

| Tool or system | Role | Evidence retained in this repository |
|---|---|---|
| Ledger Lab | Automated construction of the initial claim ledger from the paper and released code. | `ledger.yaml`, `ledger-v1.yaml`, `stats.json`, `adversary-round1.json` |
| Claude Code (reported project environment) | Assisted the project author with the reproduction workflow. | Record the exact prompts/transcript export here before publication if available. |
| Codex documentation assistant | Assisted in navigating artifacts, producing readable documentation, and organizing the final submission. | This file, `docs/`, `ERRATUM.md`, and repository history once committed |
| R and Python execution | Ran or checked the reproduction scripts and summarized saved output. | `my-reproduction/dexter-run/`, `my-reproduction/informative_truncate/` |

`ledger.yaml` records that Ledger Lab extracted the ledger on 2026-12-08 using `openai/gpt-oss-120b and others (Ledger Lab lean)`. `stats.json` records 37 claims, 12 assumptions, 10 adversarial challenges, and the automated pipeline's token/call counts.

## Retained task descriptions

The following task descriptions capture the substantive AI-assisted work. They are included so another person can understand the intended scope, even where a full conversation transcript was not saved.

1. **Build the claim ledger.** Use Ledger Lab to build a claim ledger from the selected paper and released code, including claims, assumptions, sources, statuses, and an adversarial review.
2. **Function-level check.** From the ledger alone, specify and implement `informative_truncate(weights, counters, base_gravity, learning_rate)`. Freeze the implementation and cases before inspecting the paper or authors' code; then compare the part of the function that the released code can express.
3. **Experiment-level check.** Run the authors' Dexter hinge-loss example for seeds 1 through 50 using a separate driver and record test error, sparsity, runtime, and failures for standard SGD, truncated gradient, and stabilized truncated SGD.
4. **Critical review.** Compare the ledger, paper description, released R code, and saved outputs. Record formula errors, implementation mismatches, patches, measurement choices, and limits instead of treating an AI-generated ledger as authoritative.

## Human verification and decisions

The project author, rather than an AI system, is responsible for the following decisions and checks:

- Selecting the paper and treating the Dexter result as the primary empirical reproduction.
- Keeping the authors' source unmodified and applying the crash fix only to a copied algorithm file.
- Treating five function cases as **not scored**, rather than passing them, because the released code cannot express per-feature gravity.
- Reporting both the released code's best-over-bursts test metric and the less optimistic final-burst metric.
- Reviewing and approving the erratum, code map, reflection, and citations before submission.

## Provenance gaps and action before submission

The original complete chat transcript and Ledger Lab UI settings are not stored in this folder. Before publishing, replace this paragraph with links or exported records if they are available, and add the exact name/version of the interactive coding agent used for the reproduction. Do not claim a Claude-versus-ChatGPT comparison unless both workflows and a comparison table are actually added.
