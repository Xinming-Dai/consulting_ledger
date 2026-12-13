# Collaboration guide

## Branches

- `main`: shared project overview and the reviewed side-by-side comparison.
- `mia`: Mia's reproduction materials and any Mia-only updates.
- `audrey`: Audrey's reproduction materials and any Audrey-only updates.

Each person should start from `main`, work on their named branch, push it, and open a pull request when their materials are ready to share. Merge contributor folders into `main` without rewriting their recorded raw evidence.

## Folder ownership

- Mia owns `mia/`.
- Audrey owns `audrey/`.
- Both contributors may edit `README.md`, `comparison/`, and this guide after agreeing on the change.

## Evidence conventions

For each contributor, retain:

- the initial ledger and any amended/erratum files;
- AI tool names, meaningful prompts or task descriptions, and human verification steps;
- code/data identity, environment, commands, random seeds, patches, and raw output files;
- a short reflection and citations;
- a clear separation between qualitative reproduction, quantitative reproduction, unsupported cases, and failures.

Use a pull request to add the final comparison. In particular, do not call a difference between Mia's and Audrey's outputs an AI-system effect unless the paper version, code commit, data, environment, task, and evaluation rule have been checked for comparability.
