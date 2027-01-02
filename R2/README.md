# Wrist20 R2  /  Joint 2 pitch

**20:1 forward · NEMA 23 · 8 mm motor shaft · 458 g estimated reducer · bench prototype**

[Start with gauges](fit/) · [Build guide](BUILD.md) · [Egypt sourcing](BUY.md) · [Hardware](stock.csv) · [Print quantities](prints.csv) · [Assembly STEP](assembly/Wrist20-R2.step) · [Download and open the offline viewer](Viewer.html)

![Cutaway of Wrist20 R2 showing both planetary stages and the direct output](cutaway.png)

R2 is sized around a 1.50 kg **total** moving wrist and a 4.61 N·m design case at 10 rpm. Physical capacity, wear, input link release and arm compatibility remain unverified. Use an independently supported, guarded bench fixture. A failed link can let the arm fall even with the motor powered. Keep gravity loads off this prototype.

## What changed

| Metric | R1 | R2 |
|---|---:|---:|
| Planet pins, A / B | Ø3 × 16 / 20 | Ø4 × 25 / 30 mm |
| Case bolts | M3 × 100 | M3 × 70 and 60 |
| Final gear face | 12 | 17.8 mm |
| Nominal external contact ratio A / B | 1.14 / 1.11 | 1.313 / 1.271 |
| B pin bending proxy at 4.61 N·m, two active planets | 250.3 | 120.9 MPa |
| B pitch contact proxy, same case | 60.1 | 47.3 MPa |
| Nominal reversal arc at 250 mm | 2.51 mm with ideal output hex | 2.08 mm assuming no bolted joint slip |
| Carrier overhang paths A / B in virtual slice | 2971 / 3841 | 31 / 319 |
| Estimated mass excluding motor | 342 g | 458 g |
| Max envelope across lugs, motor face to screw ends | 81.6 × 118.2 | 89 × 138.4 mm |

The extra 116 g buys wider gearing, through-pins registering the split carriers, and a larger continuous output journal. Allow around **1.14 kg** with a 680 g motor, before bracket and brake. Check the mass budget on Joint 1. This version changes the robot interface. Stationary M3 on 58 mm PCD, moving M3 on 18.5 mm PCD. See [interface and fit](BUILD.md).

All custom rigid parts are FDM prints. Buy finished metal parts. One replaceable nylon filament segment couples the input. The [engineering notes](ENGINEERING.md) explain the assumptions, remaining risks and test gates. [Bill of materials](BOM.csv) includes the reference motor. Do not mix R1 and R2 files.

| A · 5:1 | B · 4:1 |
|---|---|
| ![Stage A](mode2.png) | ![Stage B](mode3.png) |

## Reproduce

Use Python 3.11 with [the dependencies](source/requirements.txt). Run in this directory. The STEP and mesh passes are separate. The slicer audit requires PrusaSlicer console 2.9.8 or a compatible build. Its temporary toolpaths are for inspection only.

```sh
python -m pip install -r source/requirements.txt
python source/build.py --mesh
python source/build.py --step
python source/kit.py
python source/check.py
python source/install.py
python source/sweep.py
python source/clocking.py
python source/loads.py
python source/viewer.py
python source/slice_audit.py /path/to/prusa-slicer-console
```

[Static check](inspection/static.txt) · [Re-import and mesh motion](inspection/checks.txt) · [Rotating clearances](inspection/envelopes.txt) · [Installation margins](inspection/install.csv) · [Bolt engagement](inspection/engagement.csv) · [Slicer](inspection/slicer.csv)
