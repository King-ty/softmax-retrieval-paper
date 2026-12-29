# Spherical potentials and softmax retrieval

Preprints by King-ty. These manuscripts have not been peer reviewed. [Release checksums](SHA256SUMS)

## Two Phase Transitions — Gaussian Energy of Six Points on the Three-Sphere

**v0.11 · 28 December 2026** · [English preprint](six-transitions-v0.11.pdf) · [TeX source and review guide](six-transitions-v0.11-source.zip) · [Verification package](six-transitions-v0.11-verification.zip) · [BibTeX](six-transitions.bib)

At every positive inverse temperature, six points minimizing Gaussian energy on the three-sphere have one of three geometries. Two orthogonal triangles give way to two poles and a regular tetrahedron near 2.134923, then to three moving pairs near 9.843658. Exactly the adjacent types coexist at each transition. Theorem S controls the distance of near-minimizers from these branches and gives the rate at which the best single-orbit bound vanishes at each transition.

[Theorem R, page 4](https://king-ty.github.io/softmax-retrieval-paper/six-transitions-v0.11.pdf#page=4) identifies the unique orbit, apart from the winner, that attains the sharp bound near each transition. On three sides this is the competing branch. Just below the second transition, shifting both heights gives a strictly smaller coefficient. The theorem gives the four one-sided quadratic terms and the limiting loss from testing only the competing branch.

The verification package contains the proof sources, arithmetic checks, reproduction commands and kernel replay records. The Lean theorem `four_sides` derives the quadratic error bounds from the six-point estimates and includes the four limits and sharp bounds. [Section 11](https://king-ty.github.io/softmax-retrieval-paper/six-transitions-v0.11.pdf#page=27) explains the scope of the checks. The paper discloses the role of OpenAI models in drafting and verification.

**中文摘要。** 本文给出任意正逆温度下的全部最优构型和两处相变的共存分类。v0.11 证明了最优单轨稳定性系数在两处相变附近的双侧二次误差界，并算出四个单侧二次项。除最优构型自身外，三侧由竞争分支取等。第二处相变左侧附近，须同时调整两个高度才达到最优系数。[定理 R](https://king-ty.github.io/softmax-retrieval-paper/six-transitions-v0.11.pdf#page=4) 给出取等构型与定量损失。复验包说明如何用有理数复算常数、重放 Lean 证明，并用 Nanoda 独立检查导出的证明。

**Full-text comparison · 29 December 2026** · [Xie v26 and six-point Gaussian energy](https://king-ty.github.io/softmax-retrieval-paper/xie-v26/) · [中文对照](https://king-ty.github.io/softmax-retrieval-paper/xie-v26/zh.html) · [Arithmetic check](xie-v26/check.py)

The note follows up on the abstract cited in §1.3. It compares the two limiting regimes, the global distance bound for fixed Riesz energies and the local Hessian test at both Gaussian transitions. The v0.11 paper and verification files are unchanged.

Earlier versions with their original sources and checks · [v0.10](https://github.com/King-ty/softmax-retrieval-paper/tree/v0.10) · [v0.9](https://github.com/King-ty/softmax-retrieval-paper/tree/v0.9)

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
