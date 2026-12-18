# Mia and Audrey: comparison plan

## Paper that were used for accessing the ledger
We chose this paper because the course instructor is familiar with the study. We also felt that it offers a good balance between theoretical complexity and reproducibility, as the code is publicly available and the paper is relatively short. Therefore, we are less concerned about exhausting our token budget.

## Top-level observations

1. The agents conduct a check for ledger accuracy when producing the ledger-feedback.md, which we didn't anticipate---i.e. deciding not to take the ledger at face-value and instead auditing it. Our agents did find many gaps between the ledger and the paper; ledger is insufficient, unclear, or wrong. Question for the future: when the ledger creation is done, would reproducing the results using the ledger require this ledger audit as well? If the ledger often has incomplete or incorrect claims, to what degree should an agent trying to reproduce the paper's results rely on it?

2. We think that the models producing the ledger might be too primitive, as AI should be more than capable of producing a reasonable, accurate, and rigorous audit of a paper (especially the math). The two agents that we use (Claude Sonnet 5.5 High and GPT 6.3 Astra Ultra) to provide feedback for the ledgers are mostly in agreement. The structure of the ledger itself and the pipeline seem easy enough to use, only the accuracy is really suffering.


a. One formula was wrong. The ledger actually contradicted the paper.
b. Two things were unclear. The ledger named the operation but gave no formula.

Both Audery and Mia's ledger runs miss the same thing. 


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


## Joint conclusion

Write a conclusion only after checking that differences do not simply come from different data, code versions, prompts, or metric-selection rules.
