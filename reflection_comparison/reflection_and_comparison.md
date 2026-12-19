# Mia and Audrey: comparison plan

## Step 1: Selecting a paper

We chose the paper Stabilized Sparse Online Learning for Sparse Data. given its publicly available code and manageable length, there are reduced concerns about exhausting our token budget. We felt that it offers a good mix between theoretical complexity (involving proofs) and experimental results (with code): its balance theoretical and algorithmic results allow for a more direct comparison between its mathematical formulations and the corresponding code implementation. In contrast, primarily empirical studies may be more difficult to audit/verify, as their reproducibility often depends on the availability of the original datasets, data preprocessing procedures, and experimental settings, etc. etc., while only theoretical papers don't have code to experimentally corroborate results. Therefore, we considered this paper a suitable candidate for assessing the ledger's ability to verify the consistency between research claims and their implementation.

## Step 2: Using the claim ledger framework to produce the transfer kit 

In the Codespace, we provide the paper's arXiv link and the code's repository link, then run the ledger creation/transfer kit.

![ledger workflow screenshot](ledger-workflow.png)

## Step 3: Reproducing the results using the ledger

Questions request a response: 

1. "Which result should I reproduce from method_digest.md? I recommend the first because the digest gives its formula, though it leaves rounding open." Reponse: *Number of updates between rounds of weight reduction (C-DESIGN-AdaptiveBurstSize)* (to start with---later ran four other claims).

2. "After the freeze, may I download the repository listed in the kit, inspect it, and run the authors’ relevant code in the local sandbox? The reproduce-a-result skill asks for permission because this runs third-party code on your machine." *Yes, run the inspected code in the sandbox.*

## Steps 4 & 5: Evaluating the workflow

### Top-level observations

1. The agents conduct a check for ledger accuracy when producing the ledger-feedback.md, which we didn't anticipate---i.e. deciding not to take the ledger at face-value and instead auditing it. Our agents did find many gaps between the ledger and the paper; ledger is insufficient, unclear, or wrong. Question for the future: when the ledger creation is done, would reproducing the results using the ledger require this ledger audit as well? If the ledger often has incomplete or incorrect claims, to what degree should an agent trying to reproduce the paper's results rely on it?

2. We think that the models producing the ledger might be too primitive, as AI should be more than capable of producing a reasonable, accurate, and rigorous audit of a paper (especially the math). The two agents that we use (Claude Sonnet 5.5 High and GPT 6.3 Astra Ultra) to provide feedback for the ledgers are mostly in agreement. The structure of the ledger itself and the pipeline seem easy enough to use, only the accuracy is really suffering.

3. We also notice that the instructions from the github could be clearer: for example, a layman may not know that the instructions to use Claude are equally applicable to ChatGPT or another agent. A small reminder for the reader about the difference between "/use-this-method" and "/reproduce-a-result" might also be helpful if a reader hadn't read or remembered the instructions/documentation from another part of the project/repo. Also, for some reason, I blanked and initially thought that "method" meant function (as in python function/java method).

### Ledger comparison

The ledger comparison output file is in ledger-comparison.md.

There were a few types of discrepancies:

1. The ledgers actually contradict the paper.
Example: "The most consequential example is the number of updates between weight reductions. Both runs label the rule `PROVEN`. They give different formulas, and neither matches [the paper’s rule on pages 24–25](https://arxiv.org/pdf/1604.06498v3#page=24)."
2. The ledger is unclear: it names an operation but gave no formula. Example: Both ledgers name the soft-thresholding operation but omit its mathematical definition. [Equation (5) of the paper](https://arxiv.org/pdf/1604.06498v3#page=7) specifies how to reduce each weight toward zero while preserving its sign. Both reproduction attempts independently supplied the missing formula from prior knowledge, making it difficult to attribute successful reproduction to the ledger alone.
3. The ledgers disagree with one another. Example: The two ledgers give conflicting instructions for choosing the threshold for weight reduction. One specifies the smallest value satisfying a given condition, while the other specifies the least upper bound of all values satisfying that condition, consistent with [Equation (11) of the paper](https://arxiv.org/pdf/1604.06498v3#page=16). The former labels its claim `PROVEN`, while the latter labels it `ASSERTED`. The two runs therefore disagree on both the mathematical rule and the strength of its supporting evidence.

### Feedback comparison

Our two agents’ ledger feedbacks were mostly consistent despite that the ledgers themselves had discrepancies. For example, although the two ledgers provided different incorrect formulas (example above) for the number of updtaes between weight reductions, both agents independently found the error and gave the same correction. Again, we suspect it may have something to do with the more primitive models used to create the ledger compared to the expensive ones Mia and Audrey used to do the reproduction/audit.

## Step 6: Conclusion

Comments/thoughts on improvements above. Additionally, would it be possible to ask for explicit comparisons, at least for formulas, between the ledger and the paper? Perhaps this could reduce the number of at least the easily fixed errors?

We were also wondering how stable the output is/can/should be. For example, Mia directly ran both the function reproduction and the experimental reproduction, whereas Audrey started with one function, then moved to the other four, then moved to the dexter reproduction. The file structure is quite different depending on what someone chooses when prompted during the reproduction step with their agent. Perhaps this flexibility is by design so that users can choose how to use the workflow? Or because of the wide variety of papers the method could apply to?

We conclude that AI can be an invaluable tool in checking the reproducibility of results. It seems that our agents (advanced expensive models) are perhaps somewhat stable (based on only 2 outputs), whereas the ledgers are not. We think that the framework that the ledger offers is easy to use, well organized, and, provided the ledger results themselves are sufficiently accurate, very useful to someone who's interested in reproducing the results of a paper, and functionally also auditing or understanding the results.
