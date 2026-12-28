# Spherical potentials and softmax retrieval

Preprints by King-ty. These manuscripts have not been peer reviewed. [Release checksums](SHA256SUMS)

## Two Phase Transitions — Gaussian Energy of Six Points on the Three-Sphere

**v0.10 · 28 December 2026** · [English preprint](six-transitions-v0.10.pdf) · [TeX source and review guide](six-transitions-v0.10-source.zip) · [Verification package](six-transitions-v0.10-verification.zip) · [BibTeX](six-transitions.bib)

At every positive inverse temperature, six points minimizing Gaussian energy on the three-sphere have one of three geometries. Two orthogonal triangles give way to two poles and a regular tetrahedron near 2.134923, then to three moving pairs near 9.843658. Exactly the adjacent types coexist at each transition. Theorem S controls the distance of near-minimizers from these branches and gives the rate at which the best single-orbit bound vanishes at each transition.

Version 0.10 bounds the error in the linear approximation to the single-orbit coefficient by a constant times the squared distance in parameter from either transition. Appendix B proves the local regularity, and the companion adds a Lean proof of the final scalar inequality. [Earlier version v0.9](https://github.com/King-ty/softmax-retrieval-paper/tree/v0.9)

The verification package contains the proof sources, arithmetic certificates, reproduction commands and kernel replay records. Section 1.3 compares the phase diagram with prior results. References to Xie v26 concern its registered abstract. The paper discloses the role of OpenAI models in drafting and verification.

**中文摘要。** 本稿给出同一高斯能量在全部正逆温度上的相图，包含两处相变的全部共存构型，以及近极小构型的 Gram 距离估计。v0.10 在附录 B 证明，两处相变附近的单轨稳定性系数都具有二次余项。复验包内的 README.md 给出有理数复算与 Lean 重放命令。

## Two Exact Optimality Thresholds for Six Points on the Three-Sphere

**v0.8 · 24 December 2026** · [Interactive overview](https://king-ty.github.io/softmax-retrieval-paper/parity.html?lang=en) · [中文介绍](https://king-ty.github.io/softmax-retrieval-paper/parity.html?lang=zh)

[English preprint](parity-v0.8.pdf) · [中文导读](parity-guide-zh-v0.8.pdf) · [Lean proofs](parity-lean-v0.8.zip) · [Rational checks](parity-checks-v0.8.zip) · [BibTeX](parity.bib)

Place two centered equilateral triangles in orthogonal planes in four dimensions. As inverse temperature β increases, this configuration stops minimizing the average exponential interaction well before it stops minimizing the largest row. For each objective the triangles are the unique optimum before the endpoint, share the optimum with exactly one other configuration at the endpoint, and never regain optimality afterwards. We count configurations up to orthogonal transformations and relabeling.

| Objective | When the triangles minimize | Certified endpoint bounds | Other minimizer at the endpoint |
| --- | --- | --- | --- |
| Average energy E | 0 < β ≤ γ | 2.134923253724 < γ < 2.134923253725 | Two antipodal points and an orthogonal regular tetrahedron |
| Tied worst row T | 0 < β ≤ τ | 15.090318597249 < τ < 15.090318597250 | Three pairs at two heights, two of them sharing a midpoint |

The paper leaves the minimizers beyond each endpoint unclassified. For d + 2 points in dimension d ≥ 3 it also compares the average, the free and tied worst rows, and full-sphere polarization. Exact thresholds for the free worst row and polarization remain open for six points.

### Verification

- [Lean package](parity-lean-v0.8.zip) — The two six-point theorems and their dependencies include the general rigidity and ordering results in TheoremOne.lean and TheoremTwo.lean. The six-point proofs cover the precise thresholds and all equality cases through the endpoints.
- [Python archive](parity-checks-v0.8.zip) — Rational checks and data for the six-point certificates, plus the four scalar bounds for the five-point example.

Unzip either archive and follow its README.md. The paper identifies results proved only on paper, including the five-point classification. The development repository remains private.

**AI disclosure.** OpenAI models contributed to theorem formulation, mathematical derivations, proof searches, literature searches, code, formal verification, internal checks and writing.

**中文摘要。** 在四维空间的单位球面 S³ 上，正交双三角形最小化平均能量 E 的逆温度区间恰为 (0, γ]，最小化共享查询最坏行 T 的区间恰为 (0, τ]。各自端点前唯一最优，端点处分别与两极加正四面体、三组配对构型并列最优。越过相应端点后双三角形不再最优。更低温下的全部最优解尚未分类。公开 Lean 包覆盖两条六点定理及其依赖的一般结论。Python 包包括六点证书复核与五点算例的四个标量界。

**Earlier versions** · Parity and ordered transitions for exponential potentials on the sphere

[v0.7 PDF](parity-v0.7.pdf) · [Archived v0.7](https://github.com/King-ty/softmax-retrieval-paper/tree/v0.7) · [v0.6 PDF](parity-v0.6.pdf) · [Archived v0.6](https://github.com/King-ty/softmax-retrieval-paper/tree/v0.6) · [v0.5 PDF](parity-v0.5.pdf) · [Archived v0.5](https://github.com/King-ty/softmax-retrieval-paper/tree/v0.5)

---

## When Should Queries and Keys Be Tied?

**Optimal Softmax Retrieval under Total and Worst-Row Odds**

King-ty · Preprint v0.2.1 · 23 December 2026 · Not peer reviewed

[Publication page](https://king-ty.github.io/softmax-retrieval-paper/) · [English preprint](softmax-retrieval-v0.2.1.pdf) · [中文导读](softmax-guide-zh-v0.2.1.pdf) · [Rational checks](checks/) · [BibTeX](citation.bib)

For unit-vector softmax retrieval with at least two positions, every minimizer of the sum of error odds ties queries to keys. Independent queries improve the least reliable row at sufficiently low temperature in the range d + 2 ≤ n < 2d. The first correction to the scaled worst-row odds is halved. The paper also studies the optimizer geometry at n = 2d − 1 and gives a high-temperature obstruction to a two-height description.

Materials for this earlier work include the preprint, a one-page Chinese guide and three self-contained verification scripts. See [the verification instructions](checks/README.md). The [checksums](SHA256SUMS) identify the release files. Development history, full search data, manuscript source and Lean files for the earlier preprint remain private.

King-ty directed the investigation. OpenAI models assisted with the mathematical derivations, proof review, calculations and writing. Local Lean checks cover intermediate statements only. The preprint has not been peer reviewed.

本篇早期预印本配有中文导读和七点反例的验证脚本。论文讨论的是单位向量的几何优化。双高度族内的全温度比较与完整空间的低温结论适用范围不同。七点问题的精确全局切换点仍然未知。
