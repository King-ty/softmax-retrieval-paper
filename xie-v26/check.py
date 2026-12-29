"""Checks for the comparison with Wei Xie, Zenodo v26 (10.5281/zenodo.25663518).

Run python3 -BS check.py [PDF [ZENODO_RECORD_JSON]] with Python 3.10 or later.
All inputs are local. The script neither downloads nor redistributes the article.
It checks arithmetic used in the note and optionally identifies the cited file.
It does not verify either paper's theorems or the literature assessment.
"""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from itertools import permutations
import json
from pathlib import Path

NAME = "362_Riesz_Energy_v026_20261227.pdf"
SIZE = 917975
DIGEST = "3730f4cbaaeb67ef123d270f1e1d01b7f17d639da94a22c51c244d64ad90ab69"
DOI = "10.5281/zenodo.25663518"
I = range(6)
EDGES = [(i, j) for i in I for j in I if i < j]


def identify(pdf, record):
    data = pdf.read_bytes()
    assert len(data) == SIZE and data.startswith(b"%PDF-")
    assert sha256(data).hexdigest() == DIGEST
    print("PASS. Fixed PDF", SIZE, "bytes, SHA-256", DIGEST)
    if record:
        info = json.loads(record.read_text(encoding="utf-8"))
        assert str(info["id"]) == "25663518" and info["doi"] == DOI
        assert info["conceptdoi"] == "10.5281/zenodo.25560798"
        assert info["metadata"]["version"] == "v26"
        assert info["metadata"]["publication_date"] == "2026-12-26"
        item, = [f for f in info["files"] if f["key"] == NAME]
        assert item["size"] == SIZE
        assert item["checksum"] == "md5:c425f9c4c590567e20ac101dd9aed39f"
        print("PASS. Fixed Zenodo record and file metadata", DOI)


def geometry(r):
    # The two centered simplices have sizes r and 6-r.
    def entry(i, j):
        if (i < r) != (j < r):
            return Q(0), Q(0)
        m = r if i < r else 6 - r
        return (Q(1) if i == j else Q(-1, m - 1)), Q(1, m)

    def matrix(function):
        return [[function(i, j) for j in I] for i in I]

    def multiply(x, y):
        return matrix(lambda i, j: sum(x[i][k] * y[k][j] for k in I))

    gram = matrix(lambda i, j: entry(i, j)[0])
    proj = matrix(lambda i, j: entry(i, j)[1])
    square = matrix(lambda i, j: proj[i][j] ** 2)
    assert all(sum(row) == 0 for row in gram)
    assert multiply(proj, proj) == proj and sum(proj[i][i] for i in I) == 2
    assert multiply(gram, proj) == matrix(lambda i, j: 0)
    assert multiply(proj, square) == square
    assert sum(1 / (2 - 2 * gram[i][j]) for i, j in EDGES) == Q(13, 2)
    return gram


def arithmetic():
    a, b = geometry(3), geometry(2)
    distances = [sum((a[i][j] - b[p[i]][p[j]]) ** 2 for i, j in EDGES)
                 for p in permutations(I)]
    assert len(distances) == 720 and min(distances) == Q(7, 6)
    print("PASS. Both projection defects vanish. Both inverse-square sums are 13/2.")
    print("PASS. Minimum squared Gram distance over 720 vertex permutations is 7/6.")

    # R_pole - R_tetra = 2 - 3x + x^3 = (1-x)^2 (2+x).
    def row(i):
        return [sum(b[i][j] == -Q(r, 3) for j in I if j != i) for r in range(4)]

    shift = [x - y for x, y in zip(row(0), row(2))]
    product = [0] * 4
    for i, u in enumerate([1, -2, 1]):
        for j, v in enumerate([2, 1]):
            product[i + j] += u * v
    assert shift == product == [2, -3, 0, 1]
    print("PASS. The two row sums of B differ by (1-x)^2 (2+x).")

    # Given e < 3, these integer tests imply exp(-5/4) > 1/4,
    # exp(-5/6) > 1/3 and exp(-10/3) > 1/41, respectively.
    assert 3**5 < 4**4 and 5 < 6 and 3**10 < 41**3
    # Products of the two diagonal entries after division of L by b.
    a_low = Q(1, 4) * (1 + Q(3, 2) * 2) * (Q(1, 4) + Q(2, 2))
    b_low = Q(2 * 2, 3) * Q(1, 3) * (1 + Q(2 * 2, 3))
    b_high = Q(2 * 9, 3) * Q(1, 41) * (1 + Q(2 * 9, 3))
    assert (a_low, b_low, b_high) == (Q(5, 4), Q(28, 27), Q(42, 41))
    assert min(a_low, b_low, b_high) > 1
    print("PASS. Strict lower bounds on diagonal products", a_low, b_low, b_high)


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path, nargs="?")
    parser.add_argument("record", type=Path, nargs="?")
    args = parser.parse_args()
    if args.pdf:
        identify(args.pdf, args.record)
    arithmetic()


if __name__ == "__main__":
    main()
