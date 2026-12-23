# Rational checks for the seven-point comparison

King-ty · Preprint v0.2.1 · 23 December 2026

[Paper](https://king-ty.github.io/softmax-retrieval-paper/softmax-retrieval-v0.2.1.pdf) · [Project page](https://king-ty.github.io/softmax-retrieval-paper/)

Run these commands in the directory containing the three scripts, using Python 3.10 or newer. Only the standard library is needed. Use normal execution with assertions enabled.

    python3 hot.py
    python3 certificate.py
    python3 extend.py

What is checked

- hot.py checks the rational Taylor coefficients and the lower bound for the cubic polynomial in Proposition 3. The paper supplies the analytic argument for 0 < β ≤ 1/2.
- certificate.py independently bounds the harmonic row at β = 1/2 from above by 5.5871 and the entire two-height family from below by 5.5880.
- extend.py checks the closed cells of Appendix A. There are 250 for the free family on [1/2, 3/4] and 430 for the tied family on [1/2, 93/100]. It uses integer root brackets, rational arithmetic, outward rounding and exponential remainder bounds. Every cell must clear a gap of 1/10000 over the harmonic row. An assertion failure or nonzero exit indicates that the certificate did not pass.

The checks compare a feasible seven-point witness with all two-height designs in the specified ranges. They neither identify the unrestricted optimum nor locate an exact transition. They depend on the reductions in the paper. The scripts are not an end-to-end formalization.

## 中文说明

在本目录运行上面三条命令即可。无需安装第三方包，不能使用 -O 关闭断言。三个脚本分别核对命题 3 的有理系数、逆温度 1/2 处的独立证书、附录 A 的 680 个闭区间。几何化简和区间不等式的推导见论文第 7 节和附录 A。证书仅排除指定范围内的双高度最优性，不确定精确临界点。
