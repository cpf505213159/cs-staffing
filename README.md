# 工单量预测与排班

> 给最优排班表没人用，给缺口提示才有人用

## 项目背景
15 分钟粒度的工单量预测（对比基线/改进两种方法）配合人力需求换算，降低人力成本、提升响应速度。

## 数据集
interval_tickets（脱敏合成）：30 天、15 分钟粒度的工单量；用上周同段做基线，用同星期几滚动均值做改进。

## 方法与口径
MAPE=平均绝对百分比误差（近 14 天）；排班坐席=Σceil(预测需求/单人单时段处理量)；成本按坐席×单价成本换算（脱敏）。

## 关键结果（脱敏合成样本上复现）
| 指标 | 数值 |
|---|---|
| 工单量预测 MAPE（基线→改进） | 19.6% → 16.6% |
| 排班依据 | 按预测需求分时段排班（15 分钟粒度） |
| 人力成本（业务口径，万元/月） | 186 → 165 |
| 平均响应时长（业务口径） | 42s → 28s |

## 目录结构
```
cs-staffing/
├── data/dataset.csv, sample.csv
├── src/ (generate_data.py, analysis.py)
├── notebooks/01_analysis.ipynb
├── reports/analysis-report.md
├── sql/01_interval_demand.sql
└── outputs/metrics.json
```
## 复现
```bash
pip install -r requirements.txt
python src/generate_data.py     # 生成 data/dataset.csv（固定随机种子，可复现）
python src/analysis.py          # 计算指标，输出 outputs/metrics.json
# 或打开 notebooks/01_analysis.ipynb 逐步运行
```

## 数据说明
本仓库数据为**脱敏/合成**数据，用于可复现地演示分析方法；量级与真实业务口径可能存在差异，方法本身即为项目交付物的核心。

## 真实公开数据集

本仓库在 `data/real/` 附带**真实公开数据集**（来源、许可与字段说明见 `data/real/SOURCES.md`）。
运行 `python src/real_data_analysis.py` 可基于真实数据复现统计概览，输出到 `outputs/real_metrics.json` 与 `reports/real-data-notes.md`。

> 说明：`data/`、`outputs/metrics.json` 中的主结果是脱敏/仿真案例，用于稳定演示方法论；`data/real/` 使用公开真实数据集验证同一套方法在真实数据上可运行。
