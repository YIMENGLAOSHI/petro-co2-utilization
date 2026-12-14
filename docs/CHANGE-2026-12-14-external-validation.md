# petro-co2-utilization — 证据升级说明 (v1 → v2)

## 结论
绿甲醇(CO2 利用)平准成本(LCOx)模型:输入已**文献溯源**,但诚实判定 **维持 `numerically_reproduced`(第4级)**,
**未**达到 `externally_validated`。原因见下,非伪造、未硬调区间凑数。

## 改了什么
- `data/params.example.json`:uniform 区间 → 取自权威来源的可定位参数,并新增 `_sources`(含每个来源 value/basis/tier/url|doi):
  - `elec_price`: EUR 25–80/MWh — IRENA《Renewable Power Generation Costs in 2024》(全球加权 LCOE 风电 0.034、光伏 0.043 USD/kWh) + Green Chem 2025 德国终端可再生电价
  - `h2_kwh_per_kg`: 48–58 kWh/kg H2 — IEA《Global Hydrogen Review 2024》(电解 ~50–55)
  - `meoh_h2_kg_per_kg`: 0.20(化学计量 0.1875 + 损失)— Clean Energy 2026
  - `co2_cost`: EUR 30–100/t — 点源捕集 USD 34–70/t(Clean Energy 2026)
  - `co2_per_kg`: 1.38(化学计量 44/32)、`opex_frac`: 0.04
- tools 脚本:键名未变,**未改公式结构**。
- 新增 `evidence/PETRO-CO2-MEOH-0002.evidence.json`。

## 为什么维持第4级(诚实说明)
- **独立基准**(非循环):IRENA《Innovation Outlook: Renewable Methanol》(2021) e-甲醇(bio/BECCS-CO2)
  厂级全成本 **USD 800–1600/t = EUR 0.74–1.47/kg**(经 worldports.org 转引)。输入来自 IRENA-RPGC/IEA/Clean Energy,与基准不同来源集合。
- **交叉核对结果**:模型 p50 = **0.725 EUR/kg**,**落在基准带下沿 0.74 之下(约 −2%)** → 不在带内 → 诚实记 `out_of_band`。
- **根因**:模型 `capex*opex_frac/8000` 项实为 ≈0.002 EUR/kg(近零),故 p50 仅复刻“绿电电解制氢 + CO2 原料”的
  **可变成本**,缺全厂 CAPEX 摊销;而 IRENA 带是**全成本**,二者量纲不可直接比。按规范“p50 越界或基准不可比 → 保持第4级”。

## 机器可复核
- MC (methanol_lcox.py) p50 = **0.725** (p10 0.459 / p90 0.995)
- Halton 第二实现 p50 = 0.725 → **rel_dev = 0.0000 ≤ 5%**
- params sha256=`d1e08946…`, tool sha256=`34d31411…`(见 evidence 全文)
- verdict = **numerically_reproduced**(维持);externalValidation.verdict = out_of_band

## 复现
```
python tools/methanol_lcox.py
python tools/repro_independent.py
```
(Windows:跑前 `$env:PYTHONPATH=""`;打印中文需 `PYTHONIOENCODING=utf-8`。)

## 未执行
- git commit/push/PR、registry status 更新、Zenodo 发布(由主控统一处理)
