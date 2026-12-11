#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""t5_16qam_mapping.py — 16-QAM Gray vs 自然映射的 Monte Carlo BER 证据。

模型：AWGN、理想同步、最优门限（逐维最近电平）、16-QAM，每符号 4 bit。
Gray 映射与自然（二进制序）映射共用同一组电平 [-3,-1,1,3]，仅比特到电平的映射不同。
每符号 Es=10（两维各均值 5），Es/N0 = 4*Eb/N0，每维噪声方差 N0/2 = 10/(8*gamma)。

用法：
    python t5_16qam_mapping.py
    python t5_16qam_mapping.py --nbits 4000000 --seed 20261211 --json
"""

import argparse
import json
import math
import sys

import numpy as np

# Windows 默认控制台可能是 cp1252；直接跑脚本时避免中文输出 UnicodeEncodeError。
for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


def wilson_ci(k, n, z=1.96):
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return (max(0.0, centre - half), min(1.0, centre + half))


def qfunc(x):
    return 0.5 * math.erfc(x / math.sqrt(2))


def gray_to_natural(g):
    # 2-bit Gray -> 自然二进制索引（0..3）
    g1 = (g >> 1) & 1
    g0 = g & 1
    n1 = g1
    n0 = g1 ^ g0
    return (n1 << 1) | n0


def natural_to_gray(n):
    return n ^ (n >> 1)


# 自然映射：2-bit 自然序 -> 电平；Gray 映射：2-bit Gray 码 -> 自然序 -> 电平
NAT_LEVEL = np.array([-3, -1, 1, 3], dtype=float)
GRAY_LEVEL = np.array([NAT_LEVEL[gray_to_natural(g)] for g in range(4)], dtype=float)


def run_point(gamma_db, nbits, seed, mapping):
    rng = np.random.default_rng(seed)
    gamma = 10 ** (gamma_db / 10.0)
    sigma2 = 10.0 / (8.0 * gamma)  # 每维噪声方差 N0/2
    nsym = nbits // 4
    bits = rng.integers(0, 2, size=(nsym, 4), dtype=np.uint8)
    i_idx = bits[:, 0] * 2 + bits[:, 1]
    q_idx = bits[:, 2] * 2 + bits[:, 3]
    if mapping == "gray":
        i_lv, q_lv = GRAY_LEVEL[i_idx], GRAY_LEVEL[q_idx]
    else:
        i_lv, q_lv = NAT_LEVEL[i_idx], NAT_LEVEL[q_idx]
    noise = rng.normal(0.0, math.sqrt(sigma2), size=(nsym, 2))
    i_rx = i_lv + noise[:, 0]
    q_rx = q_lv + noise[:, 1]
    # 最近电平（AWGN 下最优）
    i_hat = np.argmin(np.abs(i_rx[:, None] - NAT_LEVEL[None, :]), axis=1)
    q_hat = np.argmin(np.abs(q_rx[:, None] - NAT_LEVEL[None, :]), axis=1)
    # 反解：自然序索引 -> 2-bit 自然/灰度码
    if mapping == "gray":
        i_bits = np.stack([(i_hat >> 1) & 1, i_hat & 1], axis=1)
        q_bits = np.stack([(q_hat >> 1) & 1, q_hat & 1], axis=1)
        # 索引是自然序，需映射回 Gray 码
        i_nat = i_hat
        q_nat = q_hat
        i_g = np.array([natural_to_gray(int(n)) for n in range(4)])
        q_g = np.array([natural_to_gray(int(n)) for n in range(4)])
        i_bits = np.stack([(i_g[i_nat] >> 1) & 1, i_g[i_nat] & 1], axis=1)
        q_bits = np.stack([(q_g[q_nat] >> 1) & 1, q_g[q_nat] & 1], axis=1)
    else:
        i_bits = np.stack([(i_hat >> 1) & 1, i_hat & 1], axis=1)
        q_bits = np.stack([(q_hat >> 1) & 1, q_hat & 1], axis=1)
    est = np.concatenate([i_bits, q_bits], axis=1)
    errs = int(np.sum(est != bits))
    ber = errs / nbits
    lo, hi = wilson_ci(errs, nbits)
    return dict(gamma_db=gamma_db, mapping=mapping, nbits=nbits, errors=errs,
                ber=ber, ci_lo=lo, ci_hi=hi)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nbits", type=int, default=4_000_000)
    ap.add_argument("--seed", type=int, default=20261211)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    grid = [8, 10, 12, 14]
    rows = []
    for g in grid:
        for m in ("gray", "natural"):
            rows.append(run_point(g, args.nbits, args.seed, m))
    if args.json:
        print(json.dumps({"seed": args.seed, "nbits": args.nbits,
                          "rows": rows}, ensure_ascii=False, indent=2))
        return
    print(f"seed = {args.seed} | bits/point/mapping = {args.nbits}")
    print()
    print("| 映射 | Eb/N0 (dB) | 仿真 BER | 错误数 | 样本量 | 95% Wilson CI（名义） | Gray 近似理论 BER |")
    print("|---|---|---|---|---|---|---|")
    for r in rows:
        name = "Gray" if r["mapping"] == "gray" else "自然（二进制序）"
        gamma = 10 ** (r["gamma_db"] / 10.0)
        theory = 0.75 * qfunc(math.sqrt(0.8 * gamma)) if r["mapping"] == "gray" else None
        tcol = f"{theory:.3e}" if theory is not None else "—"
        print(f"| {name} | {r['gamma_db']} | {r['ber']:.3e} | {r['errors']} | "
              f"{r['nbits']:,} | [{r['ci_lo']:.3e}, {r['ci_hi']:.3e}] | {tcol} |")
    print()
    print("理论近似：Gray 16-QAM，P_b ≈ (3/4)·Q(√(0.8·γ))，γ=Eb/N0（线性）；")
    print("条件：Gray 映射、高 SNR、最近邻近似（忽略非最近邻错误）。")
    print("CI 口径：逐 bit Wilson 为名义区间；同符号内 4 bit 相关，实际区间偏窄。")
    print()
    # Gray 相对自然映射的 BER 比与等效增益（按同 BER 插值粗估）
    by = {(r["gamma_db"], r["mapping"]): r["ber"] for r in rows}
    print("| Eb/N0 (dB) | Gray BER | 自然 BER | 自然/Gray |")
    print("|---|---|---|---|")
    for g in grid:
        a, b = by[(g, "gray")], by[(g, "natural")]
        print(f"| {g} | {a:.3e} | {b:.3e} | {b/a:.2f}× |")


if __name__ == "__main__":
    main()
