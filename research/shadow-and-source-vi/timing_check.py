"""Pack 3 timing contrasts. Ratios of means for an identical signed arm."""
from csv import DictReader
from fractions import Fraction as F
from pathlib import Path
from sys import argv

HERE = Path(__file__).resolve().parent
root = Path(argv[1]) if len(argv) > 1 else HERE / 'browse'
with (root / 'pack_3_handoff_analysis/audits.csv').open(encoding='utf-8-sig', newline='') as stream:
    data = list(DictReader(stream))

# Each tuple includes total elapsed ms, direct component ms, supported
# verdicts after veto and the rounded ratio. Decimal inputs stay exact.
expected = {
    'Qwen/Qwen3-4B-AWQ': ('56.04564312', '0.78100581', 63, 72),
    'Qwen/Qwen2.5-32B-Instruct-AWQ': ('406.14094978', '0.81241497', 72, 500),
    'Qwen/Qwen2.5-72B-Instruct-AWQ': ('786.44484675', '0.82661837', 72, 951),
}
if {r['model'] for r in data} != set(expected):
    raise ValueError('model coverage')
ids = None
for model, (wall, direct, guarded, ratio) in expected.items():
    rows = [r for r in data if r['arm'] == 'S' and r['model'] == model]
    pairs = {r['pair'] for r in rows}
    if len(rows) != 100 or len(pairs) != 100 or (ids is not None and ids != pairs):
        raise ValueError('mismatched workflow IDs')
    ids = pairs
    def mean(name):
        return sum(F(r[name]) for r in rows) / len(rows)
    t, d = mean('wall_ms'), mean('direct_total_ms')
    if (round(t,8), round(d,8), round(t/d)) != (F(wall), F(direct), ratio):
        raise ValueError('component time discrepancy')
    if any(r['model_calls'] != '1' or int(r['accepted']) != int(r['depth']) for r in rows):
        raise ValueError('expected one model call and fresh records')
    if mean('direct_releases') != F(72,100) or mean('guard_releases') != F(guarded,100):
        raise ValueError('coverage discrepancy')
    print(f'{model} signed arm, n=100, wall {float(t):.6f} ms / direct {float(d):.6f} ms = {float(t/d):.3f}x')
