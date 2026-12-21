"""Thư viện tính toán điện kỹ thuật — code gốc, chỉ dùng thư viện chuẩn.

Các công thức cơ bản cho thợ điện/PLC: dòng động cơ, sụt áp dây dẫn,
chọn MCCB, bù công suất phản kháng, định luật Ohm.
Mọi hàm đều kiểm tra đầu vào và ném ValueError khi dữ liệu không hợp lệ.
"""
from __future__ import annotations

import math

# Điện trở suất ở 20°C (Ω·mm²/m)
RESISTIVITY = {"dong": 0.0175, "nhom": 0.0282}
# Dòng định mức MCCB phổ biến (A)
MCCB_RATINGS = [6, 10, 16, 20, 25, 32, 40, 50, 63, 80, 100, 125, 160, 200, 250, 315, 400, 500, 630]


def _positive(name: str, value: float) -> float:
    if value is None or not math.isfinite(value) or value <= 0:
        raise ValueError(f"{name} phải là số dương, nhận được: {value!r}")
    return float(value)


def ohm_law(voltage: float | None = None, current: float | None = None,
            resistance: float | None = None) -> dict:
    """Tính đại lượng còn thiếu từ 2 trong 3: U (V), I (A), R (Ω)."""
    given = [x is not None for x in (voltage, current, resistance)]
    if sum(given) != 2:
        raise ValueError("Cần đúng 2 trong 3 giá trị: voltage, current, resistance")
    if voltage is None:
        voltage = _positive("current", current) * _positive("resistance", resistance)
    elif current is None:
        current = _positive("voltage", voltage) / _positive("resistance", resistance)
    else:
        resistance = _positive("voltage", voltage) / _positive("current", current)
    return {"voltage_v": round(voltage, 4), "current_a": round(current, 4),
            "resistance_ohm": round(resistance, 4), "power_w": round(voltage * current, 4)}


def motor_current(power_kw: float, voltage_v: float = 380, phases: int = 3,
                  power_factor: float = 0.85, efficiency: float = 0.9) -> float:
    """Dòng định mức động cơ (A). power_kw là công suất trục."""
    _positive("power_kw", power_kw); _positive("voltage_v", voltage_v)
    if phases not in (1, 3):
        raise ValueError("phases phải là 1 hoặc 3")
    for name, v in (("power_factor", power_factor), ("efficiency", efficiency)):
        if not 0 < v <= 1:
            raise ValueError(f"{name} phải trong (0, 1]")
    p = power_kw * 1000 / efficiency
    denom = (math.sqrt(3) if phases == 3 else 1) * voltage_v * power_factor
    return round(p / denom, 2)


def voltage_drop(current_a: float, length_m: float, section_mm2: float,
                 material: str = "dong", phases: int = 3, voltage_v: float = 380) -> dict:
    """Sụt áp trên dây dẫn. length_m là chiều dài một chiều."""
    _positive("current_a", current_a); _positive("length_m", length_m)
    _positive("section_mm2", section_mm2); _positive("voltage_v", voltage_v)
    if material not in RESISTIVITY:
        raise ValueError(f"material phải là một trong {list(RESISTIVITY)}")
    if phases not in (1, 3):
        raise ValueError("phases phải là 1 hoặc 3")
    r = RESISTIVITY[material] * length_m / section_mm2
    factor = math.sqrt(3) if phases == 3 else 2
    drop_v = factor * current_a * r
    return {"drop_v": round(drop_v, 3), "drop_percent": round(drop_v / voltage_v * 100, 3),
            "resistance_ohm": round(r, 5),
            "dat_chuan_5pct": drop_v / voltage_v * 100 <= 5}


def select_mccb(load_current_a: float, safety_factor: float = 1.25) -> dict:
    """Chọn MCCB nhỏ nhất >= dòng tải × hệ số an toàn."""
    _positive("load_current_a", load_current_a); _positive("safety_factor", safety_factor)
    need = load_current_a * safety_factor
    for rating in MCCB_RATINGS:
        if rating >= need:
            return {"mccb_a": rating, "dong_yeu_cau_a": round(need, 2)}
    raise ValueError(f"Dòng yêu cầu {need:.1f}A vượt MCCB lớn nhất trong bảng ({MCCB_RATINGS[-1]}A)")


def capacitor_kvar(power_kw: float, pf_now: float, pf_target: float = 0.95) -> float:
    """Dung lượng tụ bù (kVAr) để nâng hệ số công suất."""
    _positive("power_kw", power_kw)
    for name, v in (("pf_now", pf_now), ("pf_target", pf_target)):
        if not 0 < v < 1:
            raise ValueError(f"{name} phải trong (0, 1)")
    if pf_target <= pf_now:
        return 0.0
    tan = lambda pf: math.tan(math.acos(pf))
    return round(power_kw * (tan(pf_now) - tan(pf_target)), 2)
