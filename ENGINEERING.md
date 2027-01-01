# Wrist20 R1  /  Joint 2 engineering limits

## Sizing

For 0.45 kg at 0.25 m and 1.05 kg distributed along 0.30 m, the horizontal gravity torque is 2.65 N·m. The combined load inertia is 0.0596 kg·m². Reaching 10 rpm in 0.5 s with 0.30 N·m friction gives about 3.07 N·m. The 1.5 design multiplier gives 4.61 N·m. This applies to 1.50 kg total moving mass, including the mechanism. It excludes shock, external forces and emergency stops.

With rings fixed, carrier ratio equals 1 + ring teeth / sun teeth. A uses 12/18/48 teeth at module 1.25, B uses 12/12/36 at module 1.65. Pressure angle 24° on both, nominal external contact ratios about 1.14 and 1.11 before errors, edge rounding or deformation. These are low margins above one tooth pair. Inspect the actual contact pattern and noise. Overall ratio is 5 × 4 = 20, forward. At 200 steps/rev and 1/8 microstepping use 32,000 pulses per output revolution, 5333 pulses/s at 10 rpm. This is command resolution only.

The [motor table](inspection/motor.csv) gives ideal steady input torque. At 4.61 N·m output and assumed 72.25% combined efficiency it is 0.319 N·m at 200 rpm. At 55% efficiency it is 0.419 N·m. Measure starting drag, acceleration and running margin on the actual motor, DM542 and supply. No speed-torque curve was verified. Current limiting does not guarantee a safe output torque. The gravity axis requires an independent holding device.

Mass is based on solid printed volume at 1.03 g/cm³, approximate bearing weights, and simplified metal geometry. At nominal 342.4 g, this reducer alone adds about 0.91 N·m at a horizontal 270 mm radius from Joint 1. Add the actual 680 g motor only if it is absent from the upstream load model. The nominal actuator total is 1.02 kg before external hardware. Just 7.6 g separates the reducer estimate from 350 g. Weigh the actual assembly. Substitution with 1.15 g/cm³ filament gives roughly 365 g.

## What controls the load limit

[Screening calculations](inspection/loads.csv) use 85% efficiency per stage, 70% effective face width, equal force among the indicated active planets and a hypothetical isotropic contact modulus calculated with E = 4.5 GPa and Poisson ratio 0.35. The pitch-point Hertz calculation, simplified cantilever tooth and simply supported pin equations in [loads.py](source/loads.py) are sensitivity estimates. They do not establish allowable stresses or service life.

| B planets sharing 4.61 N·m | Pitch contact MPa | Root proxy MPa | Central-load pin bending MPa |
|---|---:|---:|---:|
| 4 | 42.5 | 11.8 | 125 |
| 2 | 60.1 | 23.6 | 250 |
| 1 | 85.1 | 47.3 | 501 |

The pin model places twice the mesh normal load at midspan. Actual bearing forces act closer to the supports. Require material certification and check bending, fatigue and seat deformation. Unequal sharing is a major concern. If only one or two planets mark, do not proceed to rated-load trials. The screening excludes root notch and print anisotropy, local hex contact, interlayer separation, frame and fastener fatigue, creep, pin migration and bearing moment life. Test the hub and both hex drives for slip under repeated reversal.

The two output bearing centres are 7 mm apart. For a 14.72 N transverse load at the flange plane, about 15.7 mm past the front bearing centre, simple statics gives about 48 N front and 33 N opposing rear reaction. An additional 20 mm overhang increases those magnitudes to about 90 and 75 N. This calculation covers transverse force only. Pitch torque acts around the shaft. Check the actual bracket offset and stiffness separately.

[Reversal estimates](inspection/reversal.csv) add mesh clearance at each carrier, reduced by following stages, and ideal regular-hex free play. Standard mesh and a true line fit on the output hex give about 2.51 mm at 250 mm radius. Just 0.04 mm extra across the output flats can raise this to about 5.00 mm. Clearances in pins, seats and elastic wind-up are additional. Match the hex fit and measure a real reversal with a dial indicator.

## Verification and bench sequence

- [Static test](inspection/static.txt) covers nominal faceted solids at home. [STEP and mesh checks](inspection/checks.txt) re-import every production STEP, verify closed STL bodies and sweep exported tooth sections at 121 positions per planet across one pitch. Standard minimum flank separation is about 0.057 mm. Printer variation can consume this.
- [Radial sweep](inspection/envelopes.txt) bounds relative motion outside the gear contacts using axial slices. Smallest gaps include bearing fits. The [virtual slice](inspection/slicer.csv) used PrusaSlicer 2.9.8 with a 0.6 nozzle, 0.62 nominal lines, 0.20 layers and supports disabled. All six inspected gear profiles had every tip visited at the sampled layer. Validate and support the actual print separately.
- No physical tests have been performed. Start isolated with a hand-driven assembly and verify ratio over 20 input turns, end play and free rotation. Reject binding, crushed bearing races, cracked bosses or missing tooth paths.
- Use a guarded, restrained test stand with an independent stop and a torque sensor. Keep clear of the sweep. Start unloaded at low speed and inspect current, temperature, wear debris and runout in both directions. Verify shutoff and independent gravity restraint separately. See [robot safeguarding guidance](https://www.osha.gov/otm/section-4-safety-hazards/chapter-4).
- With qualified supervision, verify contact on all planets, then use incremental resistance in the contained fixture. Inspect after each increment. Stop for slip, heating, unusual noise, growing lash or a change in drag. Verify repeatability, sustained load, reversals, creep and power-loss response before any robot installation. Keep the arm disconnected until independently reviewed.

## Regeneration

With Python 3.10 in an isolated environment, install source/requirements.txt. Run these commands from the project root. The optional final command uses a Windows PrusaSlicer console executable. The intermediate _mesh directory is generated locally.

    python source/build.py --mesh
    python source/build.py --step
    python source/kit.py
    python source/check.py
    python source/sweep.py
    python source/clocking.py
    python source/loads.py
    python source/viewer.py
    python source/slice_audit.py PATH_TO_PRUSA_SLICER_CONSOLE

The CAD kernel and viewer were adapted from [Print40 R5](https://github.com/paula785/pitch40-cycloidal-gearbox/tree/b8400dc/Print40-R5). The geometry and load cases are specific to Wrist20. Regenerate and recheck all dependent dimensions after edits.
