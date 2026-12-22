"""Replay two finite ledger increments. Python 3.11+, standard library only."""
import argparse
import csv
import hashlib
import subprocess
import sys
import zlib
from array import array
from collections import defaultdict
from fractions import Fraction as Q
from math import ceil, floor
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / 'Global51-56'
T = 3**15
PANELS = [f'{j}_{k}' for j in range(94, 97) for k in range(6)]
FOCUS = ('94_2', '95_2')
PER = {57: 262144, 58: 1024}
S = 355723497210153601
MICRO = 10**6
BUDGET = 187105 * MICRO


def rows(name):
    with (HERE / name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def sha(data):
    return hashlib.sha256(data).hexdigest()


def mass(panel):
    j = int(panel[:2])
    return 2 * 3**(j-28) - 1458 * (j == 96)


def charge(low, high, scale=MICRO):
    assert 0 <= low <= high
    return (low*S*scale // (6 << 741), ceil(Q(high*(S+1)*scale, 6 << 741)))


def check_totals(row, n, raw, weights):
    assert (n, 18*T-n) == (int(row['n']), int(row['open']))
    assert raw == [int(row[k+'_raw']) for k in ('lo', 'hi')]
    assert weights == [Q(row['q'+k]) for k in ('lo', 'hi')]
    lo, hi = charge(*raw)
    q, u = weights
    assert 0 < q <= u and hi < BUDGET
    room = BUDGET-hi
    safe = ceil(room/u)-1
    fail = ceil((BUDGET-lo)/q)
    assert hi+safe*u < BUDGET <= hi+(safe+1)*u
    assert lo+(fail-1)*q < BUDGET <= lo+fail*q
    keys = 'cost_lo cost_hi room open_weight_lo open_weight_hi pass_le fail_ge'
    assert [Q(row[k])*MICRO for k in keys.split()] == [
        lo, hi, room, floor(q*MICRO), ceil(u*MICRO), safe, fail]


def check_ledger():
    source = rows(OLD / 'cross/raw.tsv')
    base, = rows(OLD / 'source/56/goal.tsv')
    prior = rows(OLD / 'cross/ledger.tsv')[-1]
    assert prior['round'] == '56' and prior['paid'] == base['n']
    for k in ('open', 'cost_lo', 'cost_hi', 'room', 'pass_le', 'fail_ge'):
        assert prior[k] == base[k]
    opening = rows(OLD / 'source/52/open.tsv')
    bands = [r for r in opening if r['group'] == 'all' and 6 <= int(r['b']) <= 9]
    available = {r['group']: int(r['n']) for r in opening
                 if r['b'] == '9' and r['group'] in PANELS}
    assert len(bands) == 4 and set(available) == set(PANELS)
    assert sum(available.values()) == 19145016
    raw = [sum(int(r[k+'_raw']) for r in source) for k in ('lo','hi')]
    weights = [sum(Q(r[k]) for r in bands) for k in ('lo','hi')]
    n = sum(int(r['n']) for r in source)
    assert n + sum(int(r['n']) for r in bands) == 18*T
    check_totals(base, n, raw, weights)

    data = rows('draws.tsv')
    assert [(int(r['stage']), r['panel']) for r in data] == [
        (g, p) for g in PER for p in PANELS]
    by_key = {(int(r['stage']), r['panel']): r for r in data}
    goals = rows('ledger.tsv')
    assert [int(r['stage']) for r in goals] == list(PER)
    for r in goals:
        g = int(r['stage'])
        assert int(r['added']) == len(PANELS)*PER[g]
        inc = [0, 0]
        for p in PANELS:
            x = by_key[g,p]
            assert int(x['n']) == PER[g] <= available[p]
            available[p] -= PER[g]
            n += PER[g]
            assert 0 <= int(x['charge_lo']) <= int(x['charge_hi'])
            assert 0 < int(x['d4_lo']) <= int(x['d4_hi'])
            for i, side in enumerate(('lo', 'hi')):
                inc[i] += (mass(p) * int(x['charge_'+side])) << 172
                weights[i] -= Q(mass(p) * int(x['d4_'+side]), mass('96') << 204)
        assert charge(*inc) == tuple(Q(r['new_'+k])*MICRO for k in ('lo','hi'))
        raw = [x+y for x,y in zip(raw, inc)]
        check_totals(r, n, raw, weights)
        print('PASS ledger', g, n, 'paid,', r['open'], 'open, room', r['room'])
        if g == 57:
            for a in rows('focus.tsv'):
                assert int(a['total']) == available[a['panel']]
    assert sum(available.values()) == 14407992
    return by_key


def check_overlap(data):
    book = rows('overlap.tsv')
    assert [r['group'] for r in book] == ['all', 'overlap', 'other']
    for r, ps in zip(book, (PANELS, FOCUS, sorted(set(PANELS)-set(FOCUS)))):
        assert int(r['n']) == len(ps)*PER[58]
        raw = [sum(mass(p)*int(data[58,p]['charge_'+k]) for p in ps)
               for k in ('lo','hi')]
        assert raw == [int(r[k+'_raw']) for k in ('lo','hi')]
        assert charge(raw[0]<<172, raw[1]<<172, 10**12) == (
            Q(r['low'])*10**12, Q(r['high'])*10**12)
    buf = zlib.decompress((HERE / 'focus.zlib').read_bytes())
    width = (T+7)//8
    assert len(buf) == 2*width
    focus = rows('focus.tsv')
    assert [r['panel'] for r in focus] == list(FOCUS)
    masks = {}
    for j, r in enumerate(focus):
        bits = buf[j*width:(j+1)*width]
        assert sha(bits) == r['bitmap_sha256']
        value = int.from_bytes(bits, 'little')
        assert value.bit_length() <= T and value.bit_count() == int(r['total'])
        assert int(r['overlap']) == PER[58] == int(r['total'])-int(r['other'])
        masks[r['panel']] = bits
    print('PASS focus counts and 12-decimal cost splits')
    return masks


def check_edges():
    edges = defaultdict(set)
    below = 0
    for r in rows('edges57.tsv'):
        p, i, lo, hi = r['panel'], int(r['i']), int(r['l']), int(r['h'])
        assert p in PANELS and 0 <= i < T and i not in edges[p]
        edges[p].add(i)
        assert 0 < lo <= hi
        if hi <= 1 << 108:
            assert r['status'] == 'below_or_equal'
            below += 1
        else:
            assert lo > 1 << 108 and r['status'] == 'above'
    assert sum(map(len, edges.values())) == 843 and below == 435
    print('PASS 843 refined intervals, 435 retained at or below 256')
    return edges


def decode(path, manifest):
    blob = path.read_bytes()
    if sha(blob) != manifest.read_text().split()[0]:
        raise ValueError(f'Index SHA-256 mismatch for {path.name}')
    data = zlib.decompress(blob)
    assert len(data) == len(PANELS)*T
    return data


def check_index(path, previous, data, masks, edges):
    current = decode(path, HERE / 'index.sha256')
    old = decode(previous, OLD / 'index.sha256') if previous else None
    panel_hashes = rows('panels.tsv')
    original = rows(OLD / 'cross/partitions.tsv')
    for table in (panel_hashes, original):
        assert [r['panel'] for r in table] == PANELS
    for j, p in enumerate(PANELS):
        region = slice(j*T,(j+1)*T)
        block = current[region]
        assert block.count(0) == int(original[j]['open']) - sum(PER.values())
        assert all(block[i] == 57 for i in edges[p])
        if p in masks:
            # Little-endian bit i is set exactly at a focus class.
            bits = masks[p]
            assert all(block[8*k+i] in (0,58) for k,b in enumerate(bits)
                       if b for i in range(8) if (b >> i) & 1)
        for g in (58, 57):
            assert sha(block) == panel_hashes[j][f'index{g}_sha256']
            tag = bytes([g])
            ids = array('I')
            assert ids.itemsize == 4
            pos = block.find(tag)
            while pos != -1:
                ids.append(pos)
                pos = block.find(tag, pos+1)
            assert len(ids) == PER[g]
            if p in masks and g == 58:
                assert all((masks[p][i//8] >> (i%8)) & 1 for i in ids)
            if sys.byteorder != 'little':
                ids.byteswap()
            assert sha(ids) == data[g,p]['ids_sha256']
            block = block.replace(tag, b'\x00')
        assert sha(block) == original[j]['sha256']
        if old is not None:
            assert block == old[region]
    print('PASS 258280326 labels, 36 sorted ID lists, all 843 edge IDs,',
          '2048 actual overlaps and round 56', 'byte comparison' if old else 'digests')


def check_lean():
    version = subprocess.check_output(['lean', '--version'], cwd=HERE, text=True)
    if 'version 4.35.0-rc2,' not in version:
        raise RuntimeError(version)
    for stage, total, free in ((57,32,29), (58,35,31)):
        out = subprocess.check_output(
            ['lean','-j2','-DwarningAsError=true',f'Finite{stage}.lean'],
            cwd=HERE, text=True)
        reports = out.splitlines()
        assert len(reports) == total == len({line.split()[0] for line in reports})
        assert sum('does not depend on any axioms' in line for line in reports) == free
        for line in reports:
            assert line.startswith(f"'Global{stage}.")
            assert line.endswith(('does not depend on any axioms',
                                  'depends on axioms: [propext, Quot.sound]',
                                  'depends on axioms: [propext, Classical.choice, Quot.sound]'))
        print('PASS Lean', stage, total, 'reports,', free, 'axiom-free')


def main():
    if not __debug__:
        raise RuntimeError('Enable Python assertions')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--lean', action='store_true')
    parser.add_argument('--index', type=Path, help='Global51-58-membership.zlib')
    parser.add_argument('--previous', type=Path, help='optional Global51-56-membership.zlib')
    args = parser.parse_args()
    if args.previous and not args.index:
        parser.error('--previous requires --index')
    for line in (HERE / 'SHA256SUMS').read_text().splitlines():
        expected, filename = line.split('  ',1)
        if sha((HERE / filename).read_bytes()) != expected:
            raise ValueError(f'Checksum mismatch for {filename}')
    data = check_ledger()
    masks = check_overlap(data)
    edges = check_edges()
    if args.index:
        check_index(args.index, args.previous, data, masks, edges)
    else:
        print('SKIP ID reconciliation. Supply --index to check exact membership.')
    if args.lean:
        check_lean()


if __name__ == '__main__':
    main()
