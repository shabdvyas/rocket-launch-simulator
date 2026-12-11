#!/usr/bin/env python3
"""Rocket Launch Simulator — Tsiolkovsky rocket equation + staged launch.

Stdlib only. `python3 rocket_launch_simulator.py --demo` for a demo.
Physics: delta-v = Isp * g0 * ln(m_initial / m_final), g0 = 9.81 m/s².
"""
import argparse
import math

G0 = 9.81


def delta_v(isp_s, m_initial, m_final):
    """Delta-v in m/s from specific impulse and mass ratio."""
    if m_initial <= m_final or m_final <= 0:
        raise ValueError("Need m_initial > m_final > 0")
    if isp_s <= 0:
        raise ValueError("Isp must be positive")
    return isp_s * G0 * math.log(m_initial / m_final)


def mass_ratio(isp_s, dv):
    return math.exp(dv / (isp_s * G0))


def simulate_launch(name, stages, payload_kg):
    """Simulate a multi-stage launch. stages: list of dicts
    {name, dry_kg, fuel_kg, isp_s, thrust_kn}."""
    print(f"\n🚀 {name} — launch simulation (payload {payload_kg:,} kg)")
    print(f"{'Stage':<14}{'Delta-v':>10}{'Burn (s)':>10}{'Thrust':>10}")
    print("-" * 48)
    total_dv = 0.0
    # Upper stages ride along: mass above a stage = payload + stages above it.
    for i, st in enumerate(stages):
        mass_above = payload_kg + sum(s["dry_kg"] + s["fuel_kg"] for s in stages[i + 1:])
        m_initial = mass_above + st["dry_kg"] + st["fuel_kg"]
        m_final = mass_above + st["dry_kg"]
        dv = delta_v(st["isp_s"], m_initial, m_final)
        # burn time from thrust: mass flow = thrust / (Isp*g0)
        mass_flow = (st["thrust_kn"] * 1000) / (st["isp_s"] * G0)
        burn = st["fuel_kg"] / mass_flow if mass_flow else 0
        total_dv += dv
        print(f"{st['name']:<14}{dv:>9.0f} m/s{burn:>9.0f} s{st['thrust_kn']:>9.0f} kN")
    print("-" * 48)
    print(f"Total delta-v: {total_dv:,.0f} m/s")
    needed = 9400  # approx. delta-v to low Earth orbit
    print(f"Needed for LEO: ~{needed:,} m/s  ->  {'✅ REACHES ORBIT' if total_dv >= needed else '❌ FALLS SHORT'}")
    print(f"Margin: {total_dv - needed:+,.0f} m/s")
    return total_dv


# A Falcon-9-like two-stage example (rounded public figures)
FALCON9 = [
    {"name": "Stage 1", "dry_kg": 22000, "fuel_kg": 395000, "isp_s": 282, "thrust_kn": 7607},
    {"name": "Stage 2", "dry_kg": 4000, "fuel_kg": 92000, "isp_s": 348, "thrust_kn": 934},
]


def demo():
    print("=== Rocket Launch Simulator — Demo ===")
    dv = delta_v(300, 10000, 4000)
    print(f"Single stage: Isp 300 s, 10,000 kg -> 4,000 kg  =>  delta-v {dv:,.0f} m/s")
    print(f"Mass ratio needed for 9,400 m/s at Isp 300 s: {mass_ratio(300, 9400):.2f}:1")
    simulate_launch("Falcon-9-like", FALCON9, payload_kg=15000)
    # Timeline
    print("\nTypical launch timeline (T+ seconds):")
    for t, event in [(0, "Liftoff"), (60, "Max-Q (max aerodynamic pressure)"),
                     (162, "Stage 1 engine cutoff (MECO)"), (170, "Stage separation"),
                     (480, "Stage 2 cutoff (SECO)"), (540, "Payload deployed to orbit")]:
        print(f"  T+{t:>4} s  {event}")


def main():
    ap = argparse.ArgumentParser(description="Simulate rocket delta-v and launches.")
    ap.add_argument("--isp", type=float, help="Specific impulse in seconds")
    ap.add_argument("--m0", type=float, help="Initial (wet) mass in kg")
    ap.add_argument("--m1", type=float, help="Final (dry) mass in kg")
    ap.add_argument("--launch", action="store_true", help="Simulate the example two-stage launch")
    ap.add_argument("--demo", action="store_true", help="Run a non-interactive demo")
    args = ap.parse_args()
    if args.demo:
        demo()
    elif args.launch:
        simulate_launch("Falcon-9-like", FALCON9, payload_kg=15000)
    elif args.isp and args.m0 and args.m1:
        print(f"Delta-v: {delta_v(args.isp, args.m0, args.m1):,.0f} m/s")
    else:
        ap.print_help()
        print("\nTip: try --demo or --launch")


if __name__ == "__main__":
    main()
