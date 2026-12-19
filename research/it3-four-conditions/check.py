"""Offline, dependency-free arithmetic and package check. See README for the full run."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import permutations, product
import json
from math import comb, isqrt
from pathlib import Path
from zipfile import ZipFile

BASE = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError('Run without -O.')


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def derivative(k, axes, point, tangent, first=False):
    """Legendre sums on n cos θ + h sin θ. Normalize all integer vectors.
    The first derivative is divided by sqrt(2) so everything is rational.
    """
    N, H = dot(point, point), dot(tangent, tangent)
    assert not dot(point, tangent)
    value = F(0)
    for axis in axes:
        L = dot(axis, axis)
        a, b = dot(point, axis), dot(tangent, axis)
        x2, y2 = F(a*a, N*L), F(b*b, H*L)
        for j in range(k//2):  # constant term drops out
            m = k-2*j
            coeff = F((-1)**j * comb(k,j) * comb(2*k-2*j,k), 2**k)
            if first:
                scale = isqrt(2*N*H)
                assert scale*scale == 2*N*H
                factor = F(a*b, scale*L)
            else:
                factor = (m-1)*y2-x2
            value += coeff*m*x2**(m//2-1)*factor
    return value


def det(rows):
    if len(rows) == 1:
        return rows[0][0]
    return sum((-1)**j * c * det([r[:j]+r[j+1:] for r in rows[1:]])
               for j, c in enumerate(rows[0]))


def curvature():
    x, y, z = (1,0,0), (0,1,0), (0,0,1)
    d, m, u, v = (1,1,1), (2,1,1), (-1,1,1), (0,1,-1)
    axes = [x,y,z]
    diagonals = [(1,i,j) for i,j in product((-1,1), repeat=2)]
    rows = []
    for k, directions in [(4,axes), (6,axes), (12,axes), (12,diagonals)]:
        rows.append([derivative(k,directions,m,u,True)] + [
            derivative(k,directions,n,h) for n,h in [(x,y),(d,v),(m,u),(m,v)]])
    ref = json.loads((BASE/'results.json').read_text())['midpoint_sign_obstruction']
    assert rows == [list(map(F,r)) for r in ref['derivative_matrix']]
    assert det([r[1:] for r in rows]) and ref['rank'] == 4
    assert ref['relation'] == [-2394,-342,-1305,258,1384]
    assert all(dot(r,ref['relation']) == 0 for r in rows)


def orbit(v):
    return {tuple(i*j for i,j in zip(p,s)) for p in permutations(v)
            for s in product((-1,1), repeat=3)}


def geometry():
    # Coordinates measured in units of 1/(2 sqrt(2)).
    vertices = orbit((2,2,0))
    mids = {tuple((a+b)//2 for a,b in zip(x,y)) for x in vertices for y in vertices
            if dot(x,y) == 4}
    assert len(vertices)==12 and len(mids)==24 and mids==orbit((2,1,1))
    assert all(dot(m,m)==6 and max(map(abs,m))==2 and sum(map(abs,m))==4 for m in mids)
    # On (1,q,q) at squared radius 3/4, the two squared hull inequalities
    # have numerators 2(1+2q²)-3 and 8(1+2q²)-3(1+2q)².
    # Equality of degree <= 2 polynomials at three distinct points suffices.
    for q in map(F,[0,1,2]):
        assert 2*(1+2*q*q)-3 == (2*q-1)*(2*q+1)
        assert 8*(1+2*q*q)-3*(1+2*q)**2 == (2*q-1)*(2*q-5)
    # All five examples A/B/C/F/G breach the triangular face bound.
    # For signed normalized (sqrt(1-2t),sqrt(t),sqrt(t)) the violation
    # is 4 sqrt(t(1-2t)) > 5/3 - 2t. Check it exactly after squaring.
    models = json.loads((BASE/'results.json').read_text())['other_models']
    models.update(json.loads((BASE/'full.json').read_text()))
    for label in 'ABCFG':
        t = F(models[label]['t'])
        assert 0 < t < F(1,2) and 16*t*(1-2*t) > (F(5,3)-2*t)**2


def package():
    files = {'SHA256SUMS'}
    for line in (BASE/'SHA256SUMS').read_text().splitlines():
        digest, name = line.split('  ',1)
        assert name not in files and Path(name).name == name
        assert sha256((BASE/name).read_bytes()).hexdigest() == digest, name
        files.add(name)
    archive = BASE/'IT3_Four_Conditions.zip'
    if archive.exists():
        with ZipFile(archive) as z:
            assert sorted(z.namelist()) == sorted(files)
            for name in files:
                assert z.read(name) == (BASE/name).read_bytes(), name


if __name__ == '__main__':
    curvature()
    geometry()
    package()
    print('PASS IT3 curvature identity, midpoint geometry and package integrity')
