"""Check the finite identities without external packages. Pass --full for spectra."""
import argparse
import csv
import math
from pathlib import Path
import subprocess
import sys

from groups import qv, neg, modrank, verify_rotations
from solid_ranks import rows, add

HERE = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Use Python without -O")

# Coordinates are doubled. Each entry stores the coefficients of 1 and phi.
def dot(x,y):
    return (sum(i*k+j*l for (i,j),(k,l) in zip(x,y)),
            sum(i*l+j*k+j*l for (i,j),(k,l) in zip(x,y)))
def mul(x,y):
    vals=[dot(x,y[:1]+neg(y[1:]))]
    for i,j,k in [(1,2,3),(2,3,1),(3,1,2)]:
        vals.append(dot((x[0],x[i],x[j],x[k]),(y[i],y[0],y[k])+neg((y[j],))))
    assert all(a%2==b%2==0 for a,b in vals)
    return tuple((a//2,b//2) for a,b in vals)

def clock():
    V = qv + list(map(neg, qv))
    g = ((0,-1),(0,0),(1,0),(-1,1))
    h = ((1,0),)*4
    indices = range(120)
    assert len(set(V)) == 120 and all(dot(v,v) == (4,0) for v in V)
    tick = [V.index(mul(mul(g,v),h)) for v in V]
    assert sorted(tick) == list(indices)
    perm = list(indices)
    for k in range(1,31):
        perm = [tick[j] for j in perm]
        if k == 15:
            assert all(perm[i] == (i+60)%120 for i in indices)
        if k < 30:
            assert all(i != j for i,j in enumerate(perm))
    assert perm == list(indices)
    # N = 120 E, the integral trace of the doubled quaternion Gram matrix.
    N = [[2*a+b for w in V for a,b in [dot(v,w)]] for v in V]
    assert sum(N[i][i] for i in indices) == 8*120
    for i in indices:
        assert N[(i+60)%120] == [-v for v in N[i]]
        for j in indices:
            assert N[tick[i]][tick[j]] == N[i][j]
            assert sum(x*y for x,y in zip(N[i],N[j])) == 120*N[i][j]
    for start in (0,6):
        # T puts x_i, -y_i on opposite vertices of ray start+i. Test on
        # every input basis vector. R is the sum on each ray, D the difference.
        used = set()
        for i in range(54):
            a = start + i
            for side in (0,1):
                slot, value = a + 60*side, (-1)**side
                used.add(slot)
                assert ((slot+60)%120, value) == (a+60*(1-side), -(-1)**(1-side))
                assert (slot%60, value) == (start+i, 1 if side==0 else -1)
            assert all(N[j][a] == -N[j][a+60] for j in indices)
        assert len(used) == 108
        assert modrank([row[start:start+54] for row in N]) == 8
    print("PASS IAM clock, four 30-cycles, 60 odd directions, rank-8 frame, two embeddings")

def gradients():
    for first,expected in [(2,[5,14,27,44,54]), (1,[3,10,21,36,52,54])]:
        basis = {}
        ranks = []
        for degree in range(first,12,2):
            for row in rows(degree):
                add(row,basis)
            ranks.append(len(basis))
        assert ranks == expected
        print("PASS gradient ranks starting at degree", first, ranks)

def benchmark_table():
    path = HERE.parent / "it3-stability/IT3_Feedback/pair_sector.csv"
    def table(file):
        with file.open(newline="") as stream:
            data = list(csv.DictReader(stream))
        result = {(v["fixed_sun"],v["axis"]): v for v in data}
        assert len(result) == len(data) == 8
        return result
    old, new = table(path), table(HERE/"modes.csv")
    assert new.keys() == old.keys()
    for key, r in new.items():
        assert r["growing"] == old[key]["growing"] and int(r["growing"]) > 0
        assert math.isclose(float(r["max_real"]),float(old[key]["max_growth"]),rel_tol=1e-7)
        assert math.isclose(float(r["moment_gap"]),float(old[key]["gap"]),rel_tol=1e-7)
        assert [int(r["known_"+str(i)]) for i in range(3)] == [44,88,108]
        assert float(r["sv_ratio"]) > 1e-4
    print("PASS eight paired spectra match the IT³ ledger")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    args = parser.parse_args()
    clock()
    verify_rotations()
    gradients()
    benchmark_table()
    if args.full:
        def run(script):
            return subprocess.check_output([sys.executable,"-B",str(HERE/script)],cwd=HERE,text=True)
        print(run("mapping.py").strip())
        witnesses = run("resonance.py")
        assert witnesses == (HERE/"resonance.txt").read_text()
        print(witnesses.strip())
