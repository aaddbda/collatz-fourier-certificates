# 验收记录与复算说明

本次整理使用 Linux x86-64、Python 3.12.10、Lean 4.36.0。归档日期为 2026 年 12 月 24 日。请先在解压目录运行只读核对，后续重写结果表的命令宜放在独立副本内运行。

## 一步核对

```bash
python3 -B verify.py
```

只需 Python 标准库，建议 Python 3.10 或更新版本。请保留断言，不用 -O。该脚本在原文件上只读运行，逐一检查 SHA-256、100 条索引、G12 分层、G18 两类面板计数、G58 账本算术，以及 G94–100 跨轮输入。随后从 G99 的四档计数重新求两窗的 χ、交叉项、平方根外包、ρ 下界和精确费用，并核验窗口 6 的 81 项变更。其费用换算以 G100 的 exactC 为输入。若需从合并二阶和独立重建 C，接着运行下面的精简证书。

## 精简证书

```bash
(cd Review93-97 && python3 -B crosscheck.py)
for i in 98 99 100
do
  (cd "Global$i" && python3 -B check_compact.py && sha256sum --quiet -c SHA256SUMS) || exit 1
done
```

G100 验算器依据密集组平方和、方向、稀疏计数及固定前置量，逐一检验 17608 个格内子区间和四套费用。它不使用完整密集直方图。顶层脚本从直方图重算，两条路径相互对照。

## 本次已复跑的表格和 Lean 引理

在独立解压副本中，使用 Bash、GNU coreutils、Python 与各轮指定的 Lean。运行前后均比对各轮归档哈希。G93–97 的脚本会改写自己的计算表。

```bash
set -e
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
bash Review93-97/check-all.sh
(cd Review93-97-followup && python3 -B review.py && sha256sum --quiet -c SHA256SUMS)
bash Global98/check98.sh
bash Global99/check99.sh
bash Global100/check100.sh
python3 -B verify.py
```

[93–97 及审校反馈日志](verification/G93-97-followup.log) · [98](verification/G98.log) · [99](verification/G99.log) · [100](verification/G100.log)

本次还从 G100 所附源文件重建窗口 0 与 6。每份定点流 114791256 字节，均与历史哈希相同。重建使用 G++、C++20、OpenMP、AVX2 与 FMA。下列命令另需工作空间，已压缩的审校包省去了两份原流和编译产物。

```bash
unset G99DATA
OMP_NUM_THREADS=8 bash Global100/run100.sh
(cd Global100 && sha256sum --quiet -c SHA256SUMS)
```

[重建日志](verification/G100-rebuild.log) · [实测两流摘要](verification/rebuilt.sha256) · [原流摘要](Global100/ref/rebuilt.sha) · [G100 边界说明](Global100/CHECK.md)

## 范围与来源

- Global1–92 采用各轮 README 的历史说明。调整包内链接，未收录的旧引用保留文件名，另选取 542 份小型 TSV。原说明文件摘要在 [rounds.tsv](rounds.tsv) 末列，指向整理前版本。历史附表没有构成全部早期计算的可执行环境。
- Global93–97、98、99、100 从四个核验过的完整审校压缩包展开，保留内部路径和清单。原压缩包的 [SHA-256](verification/source-archives.sha256) 用于与另外保存的原档比较。审校反馈计算目录与 Review93-97 并列。根目录 SHA256SUMS 用于核对本次总包，文件自身除外。
- 重建两窗核实了 G100 使用的组别、得分、局部反例与压力输入。已读槽、孤峰、组权、合并矩、相关尾和、校准及支撑误差仍继承各自的历史前提。没有重跑 G1–92 的全部扫描、十窗全量标定或整体 Lean/Nanoda 验证。配套 Lean 文件覆盖其中的引理与指定数值关系。
- 未执行下一轮研究、提交或发布。各历史说明内的操作记录、旧版链接和建议只供追溯。
