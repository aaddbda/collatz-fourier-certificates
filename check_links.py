"""Cross-check the finite input boundaries without importing any experiment."""
import csv
from pathlib import Path
from collections import Counter

root = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def rows(name):
    with (root/name).open() as src:
        return list(csv.DictReader(src, delimiter='\t'))


def same(a, b):
    assert (root/a).read_bytes() == (root/b).read_bytes(), (a, b)


panels = rows('Global18/panels18.tsv')
assert len({r['panel'] for r in panels}) == len(panels) == 34
hits = rows('Global18/hits18.tsv')
counts = Counter(r['panel'] for r in hits)
assert len(hits) == 2313
assert set(counts) == {r['panel'] for r in panels}
for r in panels:
    m = r['panel']
    assert counts[m] == int(r['selected'])
    assert counts[m] + int(r['excluded']) == 3**15
    assert int(r['T']) == (16384 if '_' in m else 8388608)
regular = {r['x']: r for r in hits if '_' in r['panel']}
assert len(regular) == 670
same('Global18/hits18.tsv', 'Global42/input/hits18.tsv')
same('Global18/regular/groups.tsv', 'Global42/input/regular/groups.tsv')
for stage in ('Global43', 'Global44', 'Global45'):
    same('Global18/regular/groups.tsv', stage+'/input/groups.tsv')
    data = rows(stage+'/input/hits.tsv')
    assert len(data) == len(regular) and {r['x'] for r in data} == set(regular)
    assert all(all(regular[r['x']][k] == v for k, v in r.items()) for r in data)
same('Global42/moments81.tsv', 'Global43/ref/moments81.tsv')
same('Global42/bounds81.tsv', 'Global43/ref/bounds81.tsv')
same('Global43/ledger13_1.tsv', 'Global44/ref/ledger13_1.tsv')
same('Global44/class_sums.tsv', 'Global45/ref/class_sums.tsv')
same('Global44/ref/conv.bin', 'Global45/ref/conv.bin')
same('Global44/peak.tsv', 'Global45/peak.tsv')
same('Global44/peakcheck.tsv', 'Global45/peakcheck.tsv')
print('PASS panel counts, 670 retained classes, correlation tables and convolution fixtures')
