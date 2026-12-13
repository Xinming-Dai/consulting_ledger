# Meaningful AI-use disclosure

This file records meaningful AI involvement in the project and separates AI output from checks performed against the paper, code, and saved results.

All times are UTC. **Unknown** means that no file or session record shows the fact. The project author's computer holds the Claude Code and Codex session records. They are not in this repository.

## Tools and roles

| Tool or system | Role | Evidence retained in this repository |
|---|---|---|
| Ledger Lab | Automated construction of the initial claim ledger from the paper and released code. | `ledger.yaml`, `ledger-v1.yaml`, `stats.json`, `adversary-round1.json` |
| Claude Code 2.1.337 (VS Code extension), model Claude Sonnet 5.5 (`claude-sonnet-5-5`), 2026-12-08 and 2026-12-13 | Assisted the project author with the reproduction workflow. It ran the blind function-level check and the Dexter 50-seed run. It read the paper after the freeze and reviewed the ledger against the paper and code. A web-fetch subagent (`claude-haiku-5-5`) summarized the paper's HTML version. | `my-reproduction/informative_truncate/`, `my-reproduction/dexter-run/`, and the skills in `.claude/skills/` |
| Codex documentation assistant | Assisted in navigating artifacts, producing readable documentation, and organizing the final submission. | This file, `docs/`, `ERRATUM.md`, and repository history once committed |
| R and Python execution | Ran or checked the reproduction scripts and summarized saved output. | `my-reproduction/dexter-run/`, `my-reproduction/informative_truncate/` |

**Versions.** Codex Desktop `0.169.0-alpha.11.1` used model `gpt-5.6-terra` in a session from 2026-12-13 19:50 to 21:50. R is 4.5.0 with Matrix 1.7.3. Python is 3.13.7 with NumPy 2.4.6. Ledger Lab's own version is **unknown**.

`ledger.yaml` records that Ledger Lab extracted the ledger on 2026-12-08 using `openai/gpt-oss-120b and others (Ledger Lab lean)`. `stats.json` records 37 claims, 12 assumptions, 10 adversarial challenges, and the automated pipeline's token/call counts.

`stats.json` names two more models: `openai/gpt-oss-20b` and `qwen/qwen3.8-27b`. The pipeline made 28 calls and used 83,810 tokens in total. Which model ran which stage is **unknown**. The pipeline ran **0 executable checks**.

## Retained task descriptions

The following task descriptions capture the substantive AI-assisted work. They show another person the intended scope. This repository does not contain a full conversation transcript.

1. **Build the claim ledger.** Use Ledger Lab to build a claim ledger from the selected paper and released code. Include claims, assumptions, sources, statuses, and an adversarial review.
2. **Function-level check.** From the ledger alone, specify and implement `informative_truncate(w, counters, g0, eta)`. Freeze the implementation and cases before you inspect the paper or authors' code. Then compare the part of the function that the released code can express.
3. **Experiment-level check.** Run the authors' Dexter hinge-loss example for seeds 1 through 50 with a separate driver. Record test error, sparsity, runtime, and failures for standard SGD, truncated gradient, and stabilized truncated SGD.
4. **Critical review.** Compare the ledger, paper description, released R code, and saved outputs. Record formula errors, implementation mismatches, patches, measurement choices, and limits. Do not treat an AI-generated ledger as authoritative.
5. **Documentation (Codex).** Reorganize the reproduction folder. Draft the repository documentation, erratum, code map, and reflection from the author's answers. Set up the shared repository.

The Ledger Lab prompts and settings for task 1 are **unknown**. Tasks 2 and 3 follow the `reproduce-a-result` skill (`.claude/skills/reproduce-a-result/SKILL.md`). That skill sets the blind-test rules. The author's own prompts are in the local session records.

## Outputs produced

- **Ledger Lab:** the root ledger files (`ledger.yaml`, `ledger-v1.yaml`, `method_digest.md`, `transfer-card.md`, `reuse-checklist.md`, `author-questions.md`, `adversary-round1.json`, `stats.json`, `source.json`). Codex **rewrote** the `code-map.md` that is now in the repository. Ledger Lab's version said "No code facts were recorded".
- **Claude Code (2026-12-13), in `my-reproduction/informative_truncate/`:** `plan.md`, `gaps.md`, `implementation.py`, `cases.py`, `frozen.json` (frozen at 18:15), `reference.py`, `score.json` (5 match, 5 not scored), `ledger-feedback.md`, `report.md`.
- **Claude Code (2026-12-13), in `my-reproduction/dexter-run/`:** `run_dexter.R`, `stsgd_algorithm_hinge.patched.R` (one-line crash fix in a copy), `results_dexter_hinge_50seeds.csv` (150 rows, no failed runs), `run_log.txt`, `README.md`.
- **Codex (2026-12-13):** `README.md`, `docs/`, `ERRATUM.md`, `REFLECTION.md`, `CITATIONS.bib`, `code-map.md`, `requirements.txt`, `run_cases.py`, the `READ-ME-FIRST/` folder, the first draft of this file, the git repository and its first commit, and the top-level collaboration files.
- **This revision:** Claude Code rewrote this file on 2026-12-13 with the `asd-ste100` skill (`danyuchn/asd-ste100-skill`, commit `c5026c9`). It used the same skill to rewrite `report.md` and `ledger-feedback.md` in `my-reproduction/informative_truncate/`, and `my-reproduction/dexter-run/README.md`. It changed only wording in those three files. The files `plan.md`, `gaps.md`, `implementation.py`, `cases.py` and `frozen.json` are unchanged. Author review: pending.

## Human verification and decisions

**The project author did the following (shown in the session records):**

- The author chose the paper from the assignment's suggestion. The author also chose informative truncation as the function to rebuild.
- The author kept the test blind. The author asked for the paper early, then accepted the wait until after the freeze. The author gave no paper number in advance.
- The author allowed the authors' code to run on their laptop. The author told the AI to run the Dexter experiment.
- The author questioned the AI's statements about scope and the ledger. The AI then revised several statements.
- The author supplied the reasons for the paper choice, how the author built the ledger with Ledger Lab, and the review conclusions for the reflection.
- The author added requirements to the top-level `CLAUDE.md` and decided the shared repository layout.

**The AI tools ran these checks:**

- The skill script froze the implementation and cases by SHA-256 hash (`frozen.json`). It did this before Claude Code cloned the authors' code and before Claude Code read the paper. The script refuses to score if the files change.
- `git status` shows no change to the authors' code at commit `c80b634`. The crash fix is only in the patched copy.
- Claude Code spot-checked these paper facts in the PDF text. The facts are the per-feature gravity `g0·k̃`, the burst-size formula, the gravity schedule, and the Dexter rows of Tables 2 to 4. It did **not** check other table values or the figures.
- The web-fetch subagent made at least one reading that the PDF contradicts (about equation (12)). This issue stays open.
- Claude Code computed the Dexter means from the CSV, and Codex recomputed them. The documents match.
- No record shows a rerun of `run_dexter.R` after the original 50-seed run.

**The AI made these choices and disclosed them to the author in chat. The records do not show approval:**

- The AI kept the authors' files unchanged and patched only a copy.
- The AI counted the five per-feature cases as **not scored**.
- The AI reported both the released code's minimum test error and the last-burst error.
- The AI used the example settings from the authors' `main.R`.

**Not shown by any record:** the author's review of the erratum, code map, reflection and citations. Add a dated line here after you review them.

## Provenance gaps and remaining actions

The tool names, versions, dates and models above come from the tools' session records. They replace the earlier gap note.

Still unknown:

- Ledger Lab's version, settings, prompts and exact build time.
- Other AI tools or sessions that the author used outside those found.
- Whether the author reran the documented commands.
- Audrey's ChatGPT workflow. This folder has no record of it. Do not claim a Claude-versus-ChatGPT comparison unless both workflows and a comparison table are actually added.

This repository does not contain the session records. They hold local paths and account context. Review and redact any export before you add it.
