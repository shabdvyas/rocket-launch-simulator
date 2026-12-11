# Rocket Launch Simulator

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Platform](https://img.shields.io/badge/Platform-Terminal-lightgrey)

Simulate rocket launches with the real Tsiolkovsky rocket equation — delta-v, mass ratios, burn times and a staged launch to orbit.

## Features

- Delta-v from specific impulse and mass ratio (Tsiolkovsky equation)
- Mass ratio needed for any target delta-v
- Two-stage launch simulation with burn times and thrust
- Checks whether the rocket reaches low Earth orbit (~9,400 m/s)
- Typical launch timeline (liftoff, Max-Q, MECO, separation, SECO)

## How to Run

```bash
python3 rocket_launch_simulator.py --demo
python3 rocket_launch_simulator.py --launch
python3 rocket_launch_simulator.py --isp 300 --m0 10000 --m1 4000
```

## Example Output

```
=== Rocket Launch Simulator — Demo ===
Single stage: Isp 300 s, 10,000 kg -> 4,000 kg  =>  delta-v 2,697 m/s
Mass ratio needed for 9,400 m/s at Isp 300 s: 24.39:1

🚀 Falcon-9-like — launch simulation (payload 15,000 kg)
Stage            Delta-v  Burn (s)    Thrust
------------------------------------------------
Stage 1          3,814 m/s      144 s    7,607 kN
Stage 2          6,026 m/s      336 s      934 kN
------------------------------------------------
Total delta-v: 9,840 m/s
Needed for LEO: ~9,400 m/s  ->  ✅ REACHES ORBIT
```

## Author

**Shabd Vyas** — Junior AI Engineer
