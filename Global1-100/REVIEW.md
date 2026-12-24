> **Archival note:** This checklist is preserved from the full review bundle. Detailed intermediate tables and scripts referenced below are distributed in the release asset `Global1-100-Review.zip` ([release `finite-fourier-1-100-v1`](https://github.com/aaddbda/collatz-fourier-certificates/releases/tag/finite-fourier-1-100-v1)).

# 审校清单　Global1–100

**首要问题**　给定固定窗口输入，Global100 能否从密集平方和与一个方向条件推出两套 χ 上界，并无重复扣减地沿用 Global99 的 Q？再判断哪些输入尚须完整核生成。优先审第 1–4 项，最后核查可推广范围。

### 1　从固定费用回查四档计数

- [ ] 对照 [G99 原表](Global99/compact_result.tsv) 与 [G100 原表](Global100/compact_result.tsv)。按 `win,stop,pools` 对齐后，四行的 `exactC,exactQ,exact40` 应完全一致。G99 中 χ 列是实测上端，G100 中 χ 列是固定门槛。
- [ ] `win=0` 是连续块 L，`win=6` 是留窗校准压力样本。stop 不含右端。主方案 30、11 对应 8–29 组与第 30 组另计，对照 29、14 对应 8–28 组与第 30 组另计。两路都保留全部普通组的满分分母。
- [ ] 复算 [组权与一阶和](Global99/groups.tsv)、[分数计数](Global99/ranks.tsv)、[二阶和](Global99/second.tsv) 和 [30 条相关尾和](Global99/correlations.tsv)。独立孤峰 (29,16) 已在 L 的 P 中，不能加第二次。第 30 组在 L 有 5 点，在窗口 6 为空。
- [ ] 主方案的 L 下界为 ρ ≥ 0.420029929497，费用上端 84.873097234729。只给 40% 时会升至 84.880817901023。不要把 G98 的 31 个二阶和与 G100 的 11 个二阶和互换。

### 2　独立验算投影

- [ ] 从 [四元计数](Global99/ranks.tsv) 直接用 4Σv²−(Σv)² 求平方和，再和 [有序对分解](Global100/summary.tsv) 比较。组间交叉含两个方向。窗口 6 主方案的组内与组间净项约为 0.000756819392 与 0.001174384815。
- [ ] 复核 [推导](Global100/CHECK.md) 的符号条件、投影系数 1/3 和平方前 t ≥ 0。窗口 6 的稀疏端第 0 档偏重。L 两种方案均可改用普通柯西。检验 [K=9 及 K=12](Global100/projection.tsv) 的可用范围。
- [ ] [方向容差](Global100/tolerance.tsv) 下，窗口 6 若只证 d₀ ≤ W/2500，主方案 K=12 与对照 K=9 的上界分别为 0.002497654631、0.001497611678。两者余量很小，不要再擅加未计的噪声。

### 3　把反例当作边界测试

- [ ] [G99 整数反射](Global99/negative.tsv) 检查组内计数和能量矩对 ρ 的约束。核对 [重新计费](Global99/charges.tsv) 后的结论，ρ 失守本身推不出 Q 超支。
- [ ] 用 [G100 改动表](Global100/moves.tsv) 对 [614 个局部点](Global100/local.tsv) 重放 27 个互不相交的三点反射。核对容量、和、平方和及每组计数的多重集。实测 A/E 降至约 7.47，方向转正，两个 χ 均越线。该构造仍有 ρ ≥ 40%，未保持真实词相位与三位置关系。
- [ ] [一倍区间压力](Global100/sensitivity.tsv) 固定了组别。窗口 6 有 8195 个分数不确定点，主方案按候选档组合复核 347 点，对照 2520 点。另有 84 个可能跨组点，未计入这些数字。不要把复核数当作最低成本。

### 4　追查定价与误差来源

- [ ] 由 [精确判据表](Review93-97-followup/limits.tsv) 重算原线 min(679/8, 1.010116 Q₀)。按分数比较，区分 84.87 简化线及 U ≤ 136.62 的放宽线。
- [ ] [G98 全格表](Global98/geometry.tsv) 每窗 2201 格，16 个尖峰。[四格核查](Global98/refine.tsv) 区分单格占用与向右累计尾数。单独复核尖峰计数时，不能只算追加细分的成本。
- [ ] 由 [G97 的跨轮核对](Review93-97/crosscheck.py) 检查两项不同扣减，以及 G96 的非负六次代理和原 Π 之间的换算。路线 B 未守固定 126，守的是相对放宽。64 倍联动扰动没有与压缩方案叠加验证。
- [ ] 对照 [G93–97 原审校问题](Review93-97/REVIEW.md)，区分支撑假设、浮点误差盘、定点样本、代数引理和数值证书。

### 5　全域结论需要什么

- [ ] 先按 [G1](history/Global1/README.md) 与 [G12](history/Global12/README.md) 恢复筛选、付款、历史矩及 d 的分层边界。G58 只有既定 18 板的参照账本。L、P 相互重叠，窗口 6 仅校准未读部分。
- [ ] 说明如何在不读取逐点响应的情形下取得 A ≤ 9E 及所需方向。分别计入前缀、组别、支撑、相关尾和与稀疏点清单的生成开销。即使成功，仍须论证对未覆盖频率的统一性和总费用求和。

建议审校输出按“结论、证据文件与行名、依赖条件、问题影响、可复现步骤”逐条列示。请把公式错误、缺少前提、计算成本和待研究方向分开报告。
