# Spherical potentials and softmax retrieval

Two related preprints by King-ty. Both are unrefereed. The second treats a specific cardinality and keeps the earlier paper available at its original URLs.

## Parity and ordered transitions for exponential potentials on the sphere

**v0.7 · 24 December 2026**

[Companion page](https://king-ty.github.io/softmax-retrieval-paper/parity.html) · [English preprint](parity-v0.7.pdf) · [中文导读](parity-guide-zh-v0.7.pdf) · [Rational checks](parity-checks-v0.7.zip) · [BibTeX](parity.bib)

We compare average energy, free and tied worst-row odds, and Gaussian min–max polarization for d + 2 points in dimension d ≥ 3. Odd dimensions give strict inequalities. In even dimensions the first and last optimality boundaries of the balanced simplex pair are each strictly ordered. A single transition per objective remains unproved.

OpenAI models contributed to theorem formulation, mathematical derivations, searches, proof checks, code and writing. Appendix B gives alternative proofs for independent queries and for both temperature bounds. Lean verifies Theorem 1 and the ordering statements of Theorem 2 in real coordinates. The checks include the odd chain, the common initial interval, boundedness, all three interior inclusions, both strict endpoint orders and coexistence on the tied and polarization boundaries. The additional finiteness argument, the explicit low-temperature separation threshold and the five-point classification remain paper proofs. Lean sources remain private. The Python download checks four scalar bounds for five points using rational arithmetic.

附录 B 新增独立查询局部增长、高温区间和低温有界性的替代证明。Lean 已验证实数坐标下的定理 1 与定理 2 的排序结论，覆盖奇数点严格比较、偶数点共同起始区间与有界性、三条内点包含、两组端点严格排序，以及共享和极化问题在正边界的最优解共存。最优集只有有限多个分支的推论、显式低温分离界和五点分类仍靠纸笔证明。Lean 源码保留在私有仓库。下载包用有理数复核五点算例的四个标量界。

[Previous PDF](parity-v0.6.pdf) · [Archived v0.6](https://github.com/King-ty/softmax-retrieval-paper/tree/v0.6) · [Archived v0.5](https://github.com/King-ty/softmax-retrieval-paper/tree/v0.5)

---

## When Should Queries and Keys Be Tied?

**Optimal Softmax Retrieval under Total and Worst-Row Odds**

King-ty · Preprint v0.2.1 · 23 December 2026 · Not peer reviewed

[Publication page](https://king-ty.github.io/softmax-retrieval-paper/) · [English preprint](softmax-retrieval-v0.2.1.pdf) · [中文导读](softmax-guide-zh-v0.2.1.pdf) · [Rational checks](checks/) · [BibTeX](citation.bib)

For unit-vector softmax retrieval with at least two positions, every minimizer of the sum of error odds ties queries to keys. Independent queries improve the least reliable row at sufficiently low temperature in the range d + 2 ≤ n < 2d. The first correction to the scaled worst-row odds is halved. The paper also studies the optimizer geometry at n = 2d − 1 and gives a high-temperature obstruction to a two-height description.

This repository publishes the preprint, a one-page Chinese guide and three self-contained verification scripts. See [the verification instructions](checks/README.md). The [checksums](SHA256SUMS) identify the release files. Development history, full search data, manuscript source and Lean files are private.

King-ty directed the investigation. OpenAI models assisted with the mathematical derivations, proof review, calculations and writing. Local Lean checks cover intermediate statements only. The preprint has not been peer reviewed.

本仓库仅发布论文、中文导读和七点反例的最小验证集。论文讨论的是单位向量的几何优化。双高度族内的全温度比较与完整空间的低温结论适用范围不同。精确的全局切换点仍然未知。
