# petro-co2-utilization · 千界花园 P 系（石油替代 / Power-to-X）

> [!NOTE]
> **📌 仓库状态** · 🟡 建设中(building) · `Markdown` · 生成 2026-12-14 · **工程线**
> 🏠 [账户主页](https://github.com/YIMENGLAOSHI) ｜ 🗂 [全目录 garden-index](https://github.com/YIMENGLAOSHI/garden-index) ｜ 📜 [运营登记 garden-registry](https://github.com/YIMENGLAOSHI/garden-registry)

CO2→甲醇/C2+醇/烯烃 开放数据+统一测试标准+TEA

## 状态
- tier=1 · kind=反应平台/还原 · state=building

## 目录说明

| 目录 | 用途 |
|---|---|
| `tools/` | 原实现 `tools/methanol_lcox.py`（蒙特卡洛，固定种子，报 p10/p50/p90）与 `repro_independent.py`（Halton 低差异序列独立复算） |
| `data/` | 占位参数 `params.example.json` 与运行输出 / 独立复算输出 |
| `evidence/` | 五级证据记录（JSON，带可复算锚点） |
| `docs/` | 复用矩阵 |
| `templates/` | 能源化工域模板：预注册、对照设计、失效模式、数据纪律、阶段门评审 |

## 红线
未执行不得标 executed+；建仓/合并/发布需逐字授权。


## 复现命令

```bash
# 两个脚本都只依赖标准库、固定种子
python3 tools/methanol_lcox.py
python3 tools/repro_independent.py
# 结果对照：evidence/PETRO-CO2-MEOH-0001.evidence.json（numerically_reproduced）
```

未在本机验证：无。
