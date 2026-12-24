# Global96 Out-of-Sample Health Check (Negative Control)

> [English](README.md) · [中文](README.zh-CN.md) · [Repository Root](../README.md) · [Release `global96-healthcheck-v1`](https://github.com/aaddbda/collatz-fourier-certificates/releases/tag/global96-healthcheck-v1)

**Verdict: `STOP_LOSS_TRIGGERED` — Do not scale the unmasked 4-block factorized `L^4` proxy at conductor `j = 96`.**

On 2026-12-24 we ran a 20-panel out-of-sample stress test (`rand96_01`..`rand96_20`, all primitive with `gcd(c0, 3) = 1` and `0 < c0 < 3^69`) using the zero-dependency Windows x64 C# engine `Collatz_Global96_HealthCheck_Windows_v1.1.zip` on an Intel Core i9-14900K (128 GB RAM, 24 worker threads, wall time 2h 27m).

- Every finite certificate already archived for the fixed 18 panels in `Global1-100` remains mathematically valid as a finite statement.
- However, this negative control shows that extending the unmasked 4-block factorized `L^4` proxy to random `j = 96` panels hits severe heavy tails: **5 of 20 panels (25%) exceed the entire 3-conductor comparison line `187,105` on the top three bands (`b >= 13`) alone**, before adding `b <= 12`, `j = 95`, or `j = 94`.

## Key statistics (`b >= 13`, 20 random `j = 96` panels)

Recall that `cost_1_6` is the `1/6`-weighted single-panel contribution from the `Global51-58` ledger, and `panel_x6 = 6 * cost_1_6` scales one panel to a 6-panel `j = 96` conductor equivalent. The global comparison line for all three conductors (`j = 94, 95, 96` combined) is `187,105` (historical 6-panel `j = 96` mean `~83,050`, historical max `96_2 ~ 144,791`).

| Metric | Value | Note |
|---|---:|---|
| Median `panel_x6` (`b >= 13`) | `80,411.88` | Matches historical 6-panel mean (`~83,050`); 15/20 panels fall in `[31,188, 129,311]` |
| Mean `panel_x6` (`b >= 13`) | **`196,680.26`** | **2.45× median**; exceeds `187,105` on `j = 96`, `b >= 13` alone |
| Max `panel_x6` (`b >= 13`) | **`1,101,980.00`** | `rand96_15` (`5.89×` red line) |
| Panels `>= 144,791` (`96_2`) | **5 / 20 (25%)** | `rand96_05, 11, 12, 13, 15` |
| Panels `>= 187,105` (global line) | **5 / 20 (25%)** | All 5 exceed `187,105` on `b >= 13` alone |
| Deep bands `b = 12, 11` (`rand96_01..03`) | `+9,264` to `+13,916` | Stable `kappa ≈ 52–80`; anomaly lives exclusively in the top tail |

### Red-flag panels (`panel_x6 >= 187,105` on `b >= 13`)

| Panel | `b = 15` classes | Single-panel `cost_1_6` | Equivalent `panel_x6` | vs `187,105` | Max single peak `peak_x6` (share) | Dominant mechanism |
|---|---:|---:|---:|---:|---:|---|
| `rand96_05` | 60 | `33,059.85` | `198,359.11` | `1.06×` | `30,432.86` (`15.3%`) | Broad Block 4/3 weight uplift |
| `rand96_13` | 136 | `55,653.80` | `333,922.82` | `1.78×` | `99,772.24` (`29.9%`) | Broad weight uplift + moderate peak |
| `rand96_11` | **189** | `62,969.23` | `377,815.38` | `2.02×` | `42,218.66` (`11.2%`) | **Pure macroscopic weight surge** (`b=15 kappa = 14.78`) |
| `rand96_12` | 74 | `143,985.09` | **`863,910.55`** | **`4.62×`** | **`736,492.02` (`85.3%`)** | **Single-class 4-block resonance** (`b=15 kappa = 265.08`) |
| `rand96_15` | 116 | **`183,663.33`** | **`1,101,980.00`** | **`5.89×`** | **`835,480.65` (`75.8%`)** | **High `gm` × single-class `d^4` spike** |

Notably, even with its `1/6` panel weight, **`rand96_15` alone (`cost_1_6 = 183,663.33`) consumes `98.2%` of the entire 18-panel comparison budget `187,105`**.

## Why the unmasked proxy fails out of sample

The unmasked 4-block objective multiplies fourth powers of Fourier magnitudes across all four blocks:

$$
\mathrm{Cost}(i) \propto |F_4|^4 \cdot |F_3|^4 \cdot \sum_{v=0}^{728} |F_2(v)|^4 |F_1(v)|^4.
$$

Two distinct heavy-tail mechanisms appear in random `j = 96` panels:

1. **Macroscopic weight surge (`rand96_11`, `rand96_13`, `rand96_05`).** A factor of `~4×` larger `gm` in Block 4 (e.g. `~1.55e-4` vs `3.65e-5` on `96_0`) amplifies by `4^4 = 256×`, raising `b = 15` class counts from `18–41` to `116–189` and pushing total `panel_x6` well past `187,105` even with no dominant single spike (`kappa = 14.78` on `rand96_11`).
2. **Single-class 4-block resonance (`rand96_12`, `rand96_15`).** One residue class out of `3^15 = 14,348,907` aligning across all four blocks produces `736k–835k` in `panel_x6` by itself.
3. **Survivorship bias on 6 fixed panels.** With roughly 75% of panels landing in the mild `[31k, 129k]` region, six fixed panels can all appear healthy with probability `0.75^6 ≈ 17.8%`.

## Independent verification

1. **Built-in `96_0` selftest (`receipt/selftest.txt`)**: exact match on Block 4 `g[0] = (-4669230, 3217597)`, Block 3 `over_2p51 = 18`, and all three benchmark peak midpoints (`1787.153305`, `825.847316`, `54.844493`).
2. **Parameter validation (`panels_list.tsv`)**: all 21 `c0` values satisfy `0 < c0 < 3^69`, `c0 % 3 != 0`, and are pairwise distinct.
3. **Independent pure-Python/NumPy `complex128` spot-check** (no shared fixed-point arithmetic or binary tables):

| Panel | Class `i` | `d_hi` | Windows C# `cost_1_6` | Linux NumPy `complex128` | Ratio |
|---|---:|---:|---:|---:|---:|
| `96_0` | `6249595` | `9,566.25` | `1,787.1533` | `1,787.1931` | `1.000022` |
| `rand96_12` | `291775` | `23,664.06` | `122,740.8100` | `122,742.4112` | `1.000013` |
| `rand96_15` | `11531397` | `51,084.44` | `139,234.9000` | `139,236.8656` | `1.000014` |

## Reproduce

```bash
sha256sum --quiet -c SHA256SUMS
python3 -B verify.py
# Optional independent complex128 recomputation (requires NumPy):
python3 -B verify.py --spot-check
```

## Release artifacts

The untouched receipt archive and the reproducible Windows v1.1 tool bundle are attached to Release [`global96-healthcheck-v1`](https://github.com/aaddbda/collatz-fourier-certificates/releases/tag/global96-healthcheck-v1):

- `Global96_HealthCheck_receipt_20261224_195922.zip` (`SHA-256: cfe5bf8096fae804c9d26221ff78a9111f282425234e7b4974eb13bdb4f87d24`)
- `Collatz_Global96_HealthCheck_Windows_v1.1.zip` (`SHA-256: f84cdc8e963f4e3d096be3f967c5fe3932f17e7798779c2c946f66648fae2a34`)
- `SHA256SUMS`

## Scope boundary

This experiment provides empirical negative-control evidence against scaling the unmasked 4-block factorized `L^4` proxy at conductor `j = 96` into global FP64 compute. It does not invalidate any finite integer or Lean 4 statement proved for the fixed 18 panels in `Global1-100`.
