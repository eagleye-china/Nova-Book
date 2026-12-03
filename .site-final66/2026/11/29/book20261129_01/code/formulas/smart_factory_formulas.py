#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《智慧工厂》附录 A 核心公式库 —— 依赖标准库，可独立运行并通过自检。"""
from dataclasses import dataclass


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


def completeness(received: int, expected: int) -> float:
    return received / expected if expected else 0.0


def downsample_saving(f_original: float, f_target: float) -> float:
    return 1 - f_target / f_original if f_original else 0.0


def on_time_rate(on_time_orders: int, due_orders: int) -> float:
    return on_time_orders / due_orders if due_orders else 0.0


def classification_metrics(tp: int, fp: int, fn: int) -> dict[str, float]:
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {"precision": precision, "recall": recall, "f1": f1}


def process_capability(usl: float, lsl: float, mu: float,
                       sigma: float) -> tuple[float, float]:
    if not sigma:
        return (float("inf"), float("inf"))
    cp = (usl - lsl) / (6 * sigma)
    cpk = min((usl - mu) / (3 * sigma), (mu - lsl) / (3 * sigma))
    return (cp, cpk)


def difference_in_differences(y1_before: float, y1_after: float,
                              y0_before: float, y0_after: float) -> float:
    return (y1_after - y1_before) - (y0_after - y0_before)


def autonomy_ready(auto_closed: int, normal: int,
                   safe_degraded: int, anomalies: int) -> bool:
    r = auto_closed / normal if normal else 0.0
    s = safe_degraded / anomalies if anomalies else 0.0
    return r >= 0.7 and s >= 0.9


def self_check() -> None:
    o = OEE(480, 420, 30, 780, 760)
    assert 0 < o.value < 1
    assert completeness(3510, 3600) < 1
    assert 0 < downsample_saving(3600, 60) < 1
    assert 0 < on_time_rate(44, 50) < 1
    cp, cpk = process_capability(10, 6, 8, 0.5)
    assert cp > 0 and cpk > 0 and cpk <= cp + 1e-9
    m = classification_metrics(7, 3, 3)
    assert 0 <= m["f1"] <= 1
    did = difference_in_differences(70, 85, 68, 78)
    assert abs(did - 5) < 1e-9
    assert autonomy_ready(85, 100, 18, 20)
    print("附录 A 公式库自检 PASS")


if __name__ == "__main__":
    self_check()
