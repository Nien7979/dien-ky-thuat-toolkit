"""CLI: python3 -m src.cli motor --kw 15 | drop --a 32 --m 50 --mm2 10 | mccb --a 40 | bu --kw 100 --pf 0.8"""
import argparse, json, sys
from src.dien import motor_current, voltage_drop, select_mccb, capacitor_kvar

def main(argv=None):
    p = argparse.ArgumentParser(description="Tính toán điện kỹ thuật")
    sub = p.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("motor"); m.add_argument("--kw", type=float, required=True)
    m.add_argument("--v", type=float, default=380); m.add_argument("--phases", type=int, default=3)
    d = sub.add_parser("drop"); d.add_argument("--a", type=float, required=True)
    d.add_argument("--m", type=float, required=True); d.add_argument("--mm2", type=float, required=True)
    d.add_argument("--material", default="dong")
    b = sub.add_parser("mccb"); b.add_argument("--a", type=float, required=True)
    c = sub.add_parser("bu"); c.add_argument("--kw", type=float, required=True)
    c.add_argument("--pf", type=float, required=True); c.add_argument("--target", type=float, default=0.95)
    a = p.parse_args(argv)
    try:
        if a.cmd == "motor": out = {"dong_dong_co_a": motor_current(a.kw, a.v, a.phases)}
        elif a.cmd == "drop": out = voltage_drop(a.a, a.m, a.mm2, a.material)
        elif a.cmd == "mccb": out = select_mccb(a.a)
        else: out = {"tu_bu_kvar": capacitor_kvar(a.kw, a.pf, a.target)}
    except ValueError as e:
        print(f"Lỗi: {e}", file=sys.stderr); return 2
    print(json.dumps(out, ensure_ascii=False, indent=2)); return 0

if __name__ == "__main__":
    raise SystemExit(main())
