# Wrist20 R2  /  20:1 NEMA 23 for Joint 2

**[Open the R2 design](R2/README.md)** · [Full R2 ZIP](downloads/Wrist20-R2.zip) · [Fit kit first](downloads/Wrist20-R2-fit-kit.zip) · [Assembly STEP](R2/assembly/Wrist20-R2.step) · [Egypt hardware](R2/BUY.md) · [Build](R2/BUILD.md)

![Wrist20 R2 cutaway](R2/cutaway.png)

R2 uses Ø4 through-pins, a 17.8 mm final gear face, two shorter tie sets, a direct bolted output and an experimental replaceable nylon input link. The estimated reducer mass is 458 g excluding the motor. All custom rigid parts print on FDM. Stock metal hardware requires no machining. Confirm local stock before printing.

**Guarded bench prototype.** The 4.61 N·m case is a calculation. Load capacity and release torque remain untested. Keep the arm independently restrained. R2 has a new mounting pattern. Use files in [R2](R2/) together. The original files at repository root and the section below describe R1 only.

---

# Wrist20 R1  /  NEMA 23 Joint 2 wrist drive

**20:1 · Joint 2 pitch · 8 mm motor shaft · 342 g estimated reducer**

[Full build ZIP](downloads/Wrist20-R1.zip) · [Print-first kit](downloads/Wrist20-R1-fit-kit.zip) · [Assembly STEP](assembly/Wrist20-R1.step) · [Print schedule](prints.csv) · [Hardware](stock.csv)

![Section through the 56 mm NEMA 23 reference motor, two fixed-ring stages, bearing support and output flange](cutaway.png)

A compact, two-stage planetary reducer for a 1.50 kg **total** moving wrist assembly with the end mechanism included. Three planets drive a 5:1 first stage. Its carrier incorporates the second sun, which drives four planets at 4:1. Both suns have forward pilot bearings. Two 6803 bearings support the output. The case, gears, carriers and arm flange are printable. The design uses stock metal hardware without machining.

**Bench prototype.** 4.61 N·m is the design target. Capacity, life, thermal performance, reversal play and actual mass require measurements. Keep the gravity-loaded arm off until a guarded fixture, independent restraint, power-loss protection and structural review are in place.

| Interface | R1 nominal |
|---|---|
| Motor | Usongshine 23HS5628-8.0 reference, 47.14 mm square, 38.1 mm pilot, 8 × 21 mm shaft |
| Speed | 200 rpm input gives 10 rpm output in the same direction |
| Envelope | 81.6 mm maximum across tie ears, 113.6 mm motor face to arm face, 118.2 mm to the centre screw head |
| Installed length | 174.2 mm including the 56 mm motor, before wiring and brackets |
| Stationary front | Four M3 nuts on 56 mm bolt circle at 45°, 135°, 225°, 315° |
| Rotating face | Four M4 nuts on 35 mm bolt circle at the same angles at home, central screw projects 4.6 mm |
| Materials | 194.24 g solid PA612-CF15 estimate plus 148.16 g stock items. Add actual motor, external fasteners, restraint and supports separately |
| Production | 20 STL designs, 28 printed pieces. Also 45 calibration files and 8 alternatives |

## Start here

1. Read [Egypt purchasing notes](BUY.md) and measure the motor, hex coupler, pins and bearings. The exact hub, 3 mm slip pins and long M3 screws need confirmation before production.
2. Print the [fit kit](fit/) selectively. Follow [assembly and setup](BUILD.md), including the carrier support instructions and the clocking drawings. Check the arm bracket against the actual STEP model. No robot frame dimensions were available.
3. Extract the ZIP and open **Viewer.html** locally in a current WebGL 2 browser. Drag to rotate, zoom with the wheel and select either stage. The viewer shows ideal motion. [Source](source/) · [Individual STEP](step/) · [Print STL](print/) · [Fit alternatives](selection/).
4. Read [design limits and checks](ENGINEERING.md). Record physical results in [bench.csv](bench.csv). Until then, this is a candidate for prototype tests.

| First stage · 5:1 | Second stage · 4:1 |
|---|---|
| ![First stage](mode2.png) | ![Second stage](mode3.png) |

This is a separate Joint 2 design. The existing 40:1 Joint 1 gearbox and repository are unchanged.
