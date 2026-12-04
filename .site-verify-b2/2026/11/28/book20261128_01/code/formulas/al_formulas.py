"""
al_formulas — 铝电解核心工艺公式库（附录 A 随书源码）

所有函数带单位与边界校验；口径以本书语义层为准。
CI 自检：python -m pytest test_formulas.py
"""

from dataclasses import dataclass

# 铝电化当量 g/(A·h)
AL_EQUIVALENT = 0.3356


@dataclass
class CellInput:
    current_kA: float       # 系列电流 kA
    working_hours: float    # 时长 h
    actual_al_kg: float     # 实际产铝 kg
    avg_voltage: float      # 平均槽电压 V


def theoretical_aluminum_kg(current_kA: float, hours: float) -> float:
    """理论产铝量 kg：m = 电化当量 × 电流(A) × 时间(h) / 1000。"""
    if current_kA <= 0 or hours <= 0:
        raise ValueError("电流与时长必须为正")
    theory_g = AL_EQUIVALENT * current_kA * 1000 * hours
    return theory_g / 1000


def current_efficiency(inp: CellInput) -> float:
    """电流效率(%) = 实际产量 / 理论产量 × 100。"""
    theory = theoretical_aluminum_kg(inp.current_kA, inp.working_hours)
    if theory <= 0:
        raise ValueError("理论产量非正，检查电流与时长")
    eta = inp.actual_al_kg / theory * 100
    if not (80 <= eta <= 100):
        raise ValueError(f"电流效率 {eta:.1f}% 越界，核查计量或输入")
    return eta


def dc_power_consumption(avg_voltage: float, efficiency_pct: float) -> float:
    """吨铝直流电耗 kWh/t-Al：W ≈ 2980 × V平均 / η。"""
    if efficiency_pct <= 0:
        raise ValueError("电流效率必须为正")
    return 2980.0 * avg_voltage / (efficiency_pct / 100)


def material_unit_consumption(consumed_kg: float, output_al_kg: float) -> float:
    """某辅料单耗 kg/t-Al。"""
    if output_al_kg <= 0:
        raise ValueError("产量必须为正")
    return consumed_kg / output_al_kg * 1000


if __name__ == "__main__":
    sample = CellInput(current_kA=600, working_hours=8, actual_al_kg=1514, avg_voltage=4.05)
    eta = current_efficiency(sample)
    w = dc_power_consumption(sample.avg_voltage, eta)
    print(f"理论产量: {theoretical_aluminum_kg(sample.current_kA, sample.working_hours):.1f} kg")
    print(f"电流效率: {eta:.2f}%")
    print(f"吨铝直流电耗: {w:.1f} kWh/t-Al")
