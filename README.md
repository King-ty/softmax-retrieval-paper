# Spherical potentials and softmax retrieval

Two related preprints by King-ty. Both are unrefereed. The second treats a specific cardinality and keeps the earlier paper available at its original URLs.

## Parity and ordered transitions for exponential potentials on the sphere

**v0.5 · 23 December 2026**

[Companion page](https://king-ty.github.io/softmax-retrieval-paper/parity.html) · [English preprint](parity-v0.5.pdf) · [中文导读](parity-guide-zh-v0.5.pdf) · [Rational checks](parity-checks-v0.5.zip) · [BibTeX](parity.bib)

We compare average energy, free and tied worst-row odds, and Gaussian min–max polarization for d + 2 points in dimension d ≥ 3. Odd dimensions give strict inequalities. In even dimensions the first and last optimality boundaries of the balanced simplex pair are each strictly ordered. A single transition per objective remains unproved.

OpenAI models contributed to theorem formulation, mathematical derivations, searches, proof checks, code and writing. For n ≥ 5 unit vectors and β > 0, Lean derives the balanced pair given Gram nullity two, positive multipliers satisfying complementary slackness and query stationarity, and explicit scalar assumptions. Lean also checks selected matrix estimates and the ordering of endpoints under local comparisons. The main theorems have no end-to-end formal proof. Lean sources remain private. The rational checks use Python's standard library.

本文讨论四个球面极值问题，并对三维五点给出独立的定量算例。预印本尚未经同行评审，主定理没有完成端到端 Lean 形式化。

---

## When Should Queries and Keys Be Tied?

**Optimal Softmax Retrieval under Total and Worst-Row Odds**

King-ty · Preprint v0.2.1 · 23 December 2026 · Not peer reviewed

[Publication page](https://king-ty.github.io/softmax-retrieval-paper/) · [English preprint](softmax-retrieval-v0.2.1.pdf) · [中文导读](softmax-guide-zh-v0.2.1.pdf) · [Rational checks](checks/) · [BibTeX](citation.bib)

For unit-vector softmax retrieval with at least two positions, every minimizer of the sum of error odds ties queries to keys. Independent queries improve the least reliable row at sufficiently low temperature in the range d + 2 ≤ n < 2d. The first correction to the scaled worst-row odds is halved. The paper also studies the optimizer geometry at n = 2d − 1 and gives a high-temperature obstruction to a two-height description.

This repository publishes the preprint, a one-page Chinese guide and three self-contained verification scripts. See [the verification instructions](checks/README.md). The [checksums](SHA256SUMS) identify the release files. Development history, full search data, manuscript source and Lean files are private.

King-ty directed the investigation. OpenAI models assisted with the mathematical derivations, proof review, calculations and writing. Local Lean checks cover intermediate statements only. The preprint has not been peer reviewed.

本仓库仅发布论文、中文导读和七点反例的最小验证集。论文讨论的是单位向量的几何优化。双高度族内的全温度比较与完整空间的低温结论适用范围不同。精确的全局切换点仍然未知。
