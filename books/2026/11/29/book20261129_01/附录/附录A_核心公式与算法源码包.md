# 附录 A　核心公式与算法源码包

> 本附录汇集全书核心公式的可运行实现。公式即代码，代码即口径；所有实现依赖标准库，可独立运行并通过自检。

## A.1 公式索引

| 编号 | 公式 | 所属章节 | 量纲 |
| --- | --- | --- | --- |
| A.1 | 设备综合效率 OEE = 时间开动率 × 性能开动率 × 合格品率 | 第 1 章 | 无量纲 |
| A.2 | 数据完整率 = 实收样本 / 应采样本 | 第 5 章 | 无量纲 |
| A.3 | 多源时间戳对齐误差 ε = |(t1+δ1) − (t2+δ2)| | 第 5 章 | 时间 |
| A.4 | 别名映射一致率 = 可解析编码 / 系统编码总数 | 第 6 章 | 无量纲 |
| A.5 | 轮询周期 T_cycle = n × (t_r + t_p) | 第 7 章 | 时间 |
| A.6 | 降采样节省 = 1 − f'/f | 第 8 章 | 无量纲 |
| A.7 | 端到端时延 T_e2e = T_acq + T_edge + T_net + T_cloud + T_act | 第 9 章 | 时间 |
| A.8 | 计划达成率 = 按期完工工单 / 应完工工单 | 第 10 章 | 无量纲 |
| A.9 | 虚拟渲染对象数 ≈ k + 2b | 第 11 章 | 无量纲 |
| A.10 | 相对误差 ε = |y_r − y_h| / |y_h| | 第 12 章 | 无量纲 |
| A.11 | 精确率 P = TP/(TP+FP)、召回率 R = TP/(TP+FN) | 第 13 章 | 无量纲 |
| A.12 | 双轨偏差率 r = 超容差样本 / 对比样本 | 第 14 章 | 无量纲 |
| A.13 | 净现值 NPV = Σ(B−C)/(1+α)^t − I | 第 14 章 | 货币 |
| A.14 | 换型总时间 = Σ s_{π(k),π(k+1)} | 第 15 章 | 时间 |
| A.15 | Cp = (USL−LSL)/(6σ)、Cpk = min[(USL−μ)/(3σ), (μ−LSL)/(3σ)] | 第 16 章 | 无量纲 |
| A.16 | RTO = T_detect + T_decide + T_restore + T_verify | 第 17 章 | 时间 |
| A.17 | 双重差分 DID = (Y1后−Y1前) − (Y0后−Y0前) | 第 18 章 | 与指标同 |
| A.18 | 常规自主率 r = A/N、安全降级率 s = D/M | 第 20 章 | 无量纲 |

## A.2 核心公式库（可运行）

```python
"""智慧工厂核心公式库 —— 依赖标准库，可独立运行。"""
from dataclasses import dataclass
import math


# A.1 OEE 三因子
@dataclass(frozen=True)
class OEE:
    planned_min: float
    run_min: float
    ideal_cycle_s: float
    actual_units: int
    good_units: int

    @property
    def availability(self) -> float:
        return self.run_min / self.planned_min

    @property
    def performance(self) -> float:
        return (self.actual_units * self.ideal_cycle_s / 60.0) / self.run_min

    @property
    def quality(self) -> float:
        return self.good_units / self.actual_units

    @property
    def value(self) -> float:
        return self.availability * self.performance * self.quality


# A.2 数据完整率
def completeness(received: int, expected: int) -> float:
    return received / expected if expected else 0.0


# A.6 降采样节省
def downsample_saving(f_original: float, f_target: float) -> float:
    return 1 - f_target / f_original if f_original else 0.0


# A.8 计划达成率
def on_time_rate(on_time_orders: int, due_orders: int) -> float:
    return on_time_orders / due_orders if due_orders else 0.0


# A.11 分类指标
def classification_metrics(tp: int, fp: int, fn: int) -> dict[str, float]:
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {"precision": precision, "recall": recall, "f1": f1}


# A.15 过程能力指数
def process_capability(usl: float, lsl: float, mu: float,
                       sigma: float) -> tuple[float, float]:
    if not sigma:
        return (float("inf"), float("inf"))
    cp = (usl - lsl) / (6 * sigma)
    cpk = min((usl - mu) / (3 * sigma), (mu - lsl) / (3 * sigma))
    return (cp, cpk)


# A.17 双重差分
def difference_in_differences(y1_before: float, y1_after: float,
                              y0_before: float, y0_after: float) -> float:
    return (y1_after - y1_before) - (y0_after - y0_before)


# A.18 自主化双重判据
def autonomy_ready(auto_closed: int, normal: int,
                   safe_degraded: int, anomalies: int) -> bool:
    r = auto_closed / normal if normal else 0.0
    s = safe_degraded / anomalies if anomalies else 0.0
    return r >= 0.7 and s >= 0.9


if __name__ == "__main__":
    o = OEE(480, 420, 30, 780, 760)
    assert 0 < o.value < 1
    assert completeness(3510, 3600) < 1
    assert 0 < downsample_saving(3600, 60) < 1
    cp, cpk = process_capability(10, 6, 8, 0.5)
    assert cp > 0 and cpk > 0 and cpk <= cp + 1e-9
    m = classification_metrics(7, 3, 3)
    assert 0 <= m["f1"] <= 1
    did = difference_in_differences(70, 85, 68, 78)
    assert abs(did - 5) < 1e-9
    assert autonomy_ready(85, 100, 18, 20)
    print("附录 A 公式库自检 PASS")
```

## A.3 运行与自检

```bash
python books/book20261129_01/code/formulas/smart_factory_formulas.py
# 预期输出：附录 A 公式库自检 PASS
```

## A.4 使用纪律

1. 公式的输入口径须与语义层一致（第 6 章），否则结果不可比；
2. 阈值（如自主化判据的 0.7/0.9）以本厂基线与场景风险设定，不机械套用；
3. 公式变更须版本化并留影响分析，历史数据按各自版本解释；
4. 本附录实现为参考口径，工程落地须结合实际量纲与约束校验。
