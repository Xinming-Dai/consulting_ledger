# Mia and Audrey: comparison plan

## Top-level observations

The agents conduct a check for ledger accuracy when producing the ledger-feedback.md, which we didn't anticipate---i.e. deciding not to take the ledger at face-value and instead auditing it. Question for the future: when the ledger creation is done, reproducing the results using the ledger

Complete this file only after both contributions are present and each result can be traced to its own code, ledger, and output files.

## Comparison question

How did the two AI-assisted workflows differ in ledger construction, reproduction planning, source verification, and conclusions about the same paper?

## Controlled context

| Factor | Mia | Audrey | Comparable? |
|---|---|---|---|
| Paper/version | | | |
| Code commit | | | |
| Data file/version | | | |
| Main AI system | | | |
| Other AI tools | | | |
| Task descriptions/prompts retained | | | |
| Environment | | | |
| Reproduction target | | | |
| Metric rule | | | |

## Side-by-side findings

| Topic | Mia | Audrey | Evidence links |
|---|---|---|---|
| Ledger coverage | | | |
| Formula/code discrepancies | | | |
| Reproduction outcome | | | |
| Failure modes | | | |
| Human verification required | | | |

# Our thoughts
1. We thought the ledger compares the paper and the code, and then we let our agent to find the gap between the two. However, it seems that our agent also finds the gap between the ledger and the paper. We therefore are wondering why do we still use the ledger if the ledger is often wrong? 

a. One formula was wrong. The ledger actually contradicted the paper.
b. Two things were unclear. The ledger named the operation but gave no formula.

## Joint conclusion

Write a conclusion only after checking that differences do not simply come from different data, code versions, prompts, or metric-selection rules.
