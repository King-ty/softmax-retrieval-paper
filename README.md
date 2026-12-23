# When Should Queries and Keys Be Tied?

**Optimal Softmax Retrieval under Total and Worst-Row Odds**

King-ty · Preprint v0.2.1 · 23 December 2026 · Not peer reviewed

[Publication page](https://king-ty.github.io/softmax-retrieval-paper/) · [English preprint](softmax-retrieval-v0.2.1.pdf) · [中文导读](softmax-guide-zh-v0.2.1.pdf) · [Rational checks](checks/) · [BibTeX](citation.bib)

For unit-vector softmax retrieval with at least two positions, every minimizer of the sum of error odds ties queries to keys. Independent queries improve the least reliable row at sufficiently low temperature in the range d + 2 ≤ n < 2d. The first correction to the scaled worst-row odds is halved. The paper also studies the optimizer geometry at n = 2d − 1 and gives a high-temperature obstruction to a two-height description.

This repository publishes the preprint, a one-page Chinese guide and three self-contained verification scripts. See [the verification instructions](checks/README.md). The [checksums](SHA256SUMS) identify the release files. Development history, full search data, manuscript source and Lean files are private.

King-ty directed the investigation. OpenAI models assisted with the mathematical derivations, proof review, calculations and writing. Local Lean checks cover intermediate statements only. The preprint has not been peer reviewed.

本仓库仅发布论文、中文导读和七点反例的最小验证集。论文讨论的是单位向量的几何优化。双高度族内的全温度比较与完整空间的低温结论适用范围不同。精确的全局切换点仍然未知。
