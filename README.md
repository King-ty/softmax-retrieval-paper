# Spherical potentials and softmax retrieval

Two related preprints by King-ty. Both are unrefereed. The second treats a specific cardinality and keeps the earlier paper available at its original URLs.

## Parity and ordered transitions for exponential potentials on the sphere

**v0.6 · 24 December 2026**

[Companion page](https://king-ty.github.io/softmax-retrieval-paper/parity.html) · [English preprint](parity-v0.6.pdf) · [中文导读](parity-guide-zh-v0.6.pdf) · [Rational checks](parity-checks-v0.6.zip) · [BibTeX](parity.bib)

We compare average energy, free and tied worst-row odds, and Gaussian min–max polarization for d + 2 points in dimension d ≥ 3. Odd dimensions give strict inequalities. In even dimensions the first and last optimality boundaries of the balanced simplex pair are each strictly ordered. A single transition per objective remains unproved.

OpenAI models contributed to theorem formulation, mathematical derivations, searches, proof checks, code and writing. Appendix B adds a proof of local growth using Gram errors and an alternative simplex bound for polarization. Lean verifies Theorem 1 in real coordinates. For even cardinalities, it also verifies the last two interior inclusions of Theorem 2 and coexistence at positive boundaries for the tied and polarization objectives. The first inclusion, the complete endpoint ordering, the full odd chain and the five-point classification still lack complete formal proofs. Lean sources remain private. The Python download checks four scalar bounds for five points using rational arithmetic.

附录 B 新增了用 Gram 偏差证明局部增长的方法，以及极化问题的单形上界证明。Lean 已验证定理 1 的实数坐标版本。偶数点时，定理 2 的后两个内点包含，以及共享与极化问题在正边界处的最优解共存也已验证。首个内点包含、完整的端点排序、奇数点完整不等式链和五点分类尚未全部形式化。Lean 源码保留在私有仓库。下载包用有理数复核五点算例的四个标量界。

[Archived v0.5](https://github.com/King-ty/softmax-retrieval-paper/tree/v0.5) · [Previous PDF](parity-v0.5.pdf)

---

## When Should Queries and Keys Be Tied?

**Optimal Softmax Retrieval under Total and Worst-Row Odds**

King-ty · Preprint v0.2.1 · 23 December 2026 · Not peer reviewed

[Publication page](https://king-ty.github.io/softmax-retrieval-paper/) · [English preprint](softmax-retrieval-v0.2.1.pdf) · [中文导读](softmax-guide-zh-v0.2.1.pdf) · [Rational checks](checks/) · [BibTeX](citation.bib)

For unit-vector softmax retrieval with at least two positions, every minimizer of the sum of error odds ties queries to keys. Independent queries improve the least reliable row at sufficiently low temperature in the range d + 2 ≤ n < 2d. The first correction to the scaled worst-row odds is halved. The paper also studies the optimizer geometry at n = 2d − 1 and gives a high-temperature obstruction to a two-height description.

This repository publishes the preprint, a one-page Chinese guide and three self-contained verification scripts. See [the verification instructions](checks/README.md). The [checksums](SHA256SUMS) identify the release files. Development history, full search data, manuscript source and Lean files are private.

King-ty directed the investigation. OpenAI models assisted with the mathematical derivations, proof review, calculations and writing. Local Lean checks cover intermediate statements only. The preprint has not been peer reviewed.

本仓库仅发布论文、中文导读和七点反例的最小验证集。论文讨论的是单位向量的几何优化。双高度族内的全温度比较与完整空间的低温结论适用范围不同。精确的全局切换点仍然未知。
