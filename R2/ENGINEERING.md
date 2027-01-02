# Engineering notes  /  R2

## Load and motor

Horizontal gravity gives 9.81 × (0.45 × 0.25 + 1.05 × 0.15) = 2.649 N·m. The point mass and 0.30 m uniform link give J = 0.059625 kg·m². Reaching 10 rpm in 0.5 s adds 0.125 N·m. Adding 0.30 N·m for friction and multiplying by 1.5 gives 4.61 N·m. Recalculate if the moving masses, acceleration or lever arms change. A separate 458 g reducer 270 mm from J1 contributes about 1.21 N·m horizontally, around 0.31 N·m above R1. At that radius the 680 g motor contributes another 1.80 N·m if excluded from the arm budget.

Two fixed rings give (1 + 48/12) × (1 + 36/12) = 20. At 200 full steps/rev and 1/8 microsteps this means 32,000 pulses/output turn, 5,333 per second at 10 rpm. Measure actual torque at 200 rpm with the intended 24 V supply, driver and ramp. The [motor table](inspection/motor.csv) gives 0.319 N·m at 72.25% assumed efficiency, 0.419 at 55%, before additional reserve. Neither efficiency nor a pull-out curve has been measured. A stalled mechanism can overload at much less than full current. A 1.26 N·m holding torque times 20 gives 25.2 N·m ideally. Running efficiency does not predict stalled torque.

Use the driver label and matching manual. Distinguish peak, RMS and standstill current. [DM542E reference](https://www.leadshine.com/upfiles/downloads/d5375bf4c28b5c75b2d150c9762781c9_1651052967281.pdf) applies only to that variant. Start at the lowest working current unloaded in a fixture. No universal 1 A cap or stepper setting protects the gearbox.

## Load sharing and wear

[Profiles](inspection/profiles.csv) use 22° involutes with modified addenda, root relief and rounding. The analytical external ratio excludes manufacturing deviations, rounding and loaded deformation. A 0.6 mm nozzle needs variable-width paths on the narrow A tips. [Slice data](inspection/slicer.csv) sampled the expected 12/18/48 and 12/12/36 tips in a representative layer. The path test cannot check bonding, warping or wear.

[Load cases](inspection/loads.csv) use 85% efficiency per stage, 70% effective face, one to all planets active, and one pitch-line contact per active path. Normal load Fn = input torque / (sun pitch radius × active count × cos pressure angle). Pitch Hertz proxy = sqrt(Fn E* / (π b R*)), with identical isotropic E = 4.5 GPa, ν = 0.35. Reciprocal curvature is the sum of reciprocal pitch radii divided by sin pressure angle. Root proxy is a rectangular cantilever. The pin assumes a central 2 Fn force across the cage opening plus 2.8 mm. Through-pins register the plates. The calculation credits only the first socket region and ignores flexible supports.

At 4.61 N·m on **one** B planet, contact rises to 67.0 MPa and pin bending to 242 MPa. If using 45 MPa as a tentative contact screen even the two-planet case exceeds it. At 3.07 N·m with two active paths contact falls to about 38.6 MPa. There is no established allowable for these printed flanks. Check contact transfer, pin grade, creep, root fatigue, layer separation, abrasion and hub slip. A 10 N·m or continuous 4.61 N·m rating cannot be inferred.

## Reversal and clamp

[Reversal model](inspection/reversal.csv) includes the two meshes in each stage via j/(4 × 20.1) + j/21.36 radians, the input AF12 fit and two link socket clearances reflected through 20. Each planet variant is labeled by effective j, averaging the fixed and planet tooth allowances. Default gives 2.08 mm at 250 mm. No AF14 output socket remains. This assumes the clamped interfaces stay fixed. Elasticity, pin fit, wear and arm slip add error. For example 0.28 mm travel at 9.25 mm bolt radius alone would mean ~7.6 mm at 250 mm if preload is lost. At 4.61 N·m, two M3 shanks carrying torque at this radius would each see 249 N, about 28 MPa projected on a 3 mm plate. Friction alone at μ = 0.2 and 10 mm effective radius would need ~2.3 kN total clamp load. This is a sensitivity case, never a tightening prescription for polymer. Use witness marks and test preload retention. Support external overturning moments separately.

## Overload experiment and release gates

The input has a replaceable 1.75 mm nylon link between the driver and sun. [Shear proxy](inspection/link.csv) uses a single plane at 10.8 mm radius. At 0.32 N·m input it sees ~12.3 MPa average shear. Bending across the face gap, moisture, hole pressure and heat can change release drastically. The link may jam or fail first. No calibrated trip point exists.

1. Mechanically block the arm, isolate power for assembly, guard moving parts and use an independent load-side brake or catch that works with a disconnected gearbox. See [machine guarding](https://www.osha.gov/etools/machine-guarding/introduction). Keep people outside the motion envelope.
2. Use a guarded torque fixture and transducer on the driver and sun alone. Measure operating torque and release scatter in both directions across representative dry, conditioned and warm links. Test at least ten per condition as an initial screen. Reject if normal peaks overlap release or release exceeds a separately demonstrated damage threshold. Keep the brake independent. Never substitute a steel pin.
3. Verify mount rigidity, fastener seating, bearing retention and free rotation. Turn 20 complete input revolutions per direction for one output revolution. Measure lash with a 250 mm indicator arm at identical light reversing forces. Record the unloaded baseline.
4. Run unloaded first. Increase controlled resisting load in steps toward 2.65 and 3.07 N·m only after successful inspection. Log input/output torque, temperature, position loss, current, noise, end float and play at each step. Stop for drag, temperature drift, loose bolts, dust, tooth marks concentrated on one planet, shaft movement or growing play.
5. Require a separate guarded proof and endurance program for 4.61 N·m, expected duty cycle, repeated reversals, loss of power and overload. Verify the independent brake first. Real arm use remains outside this prototype release.

## What the digital checks cover

The mesh assembly check intersects candidate solids at home. The envelope check bounds relative motions except tooth meshes. The tooth check samples 121 positions per repeating pitch, seven installed planet positions and three clearances. Installation checks cover circular axial fits and nut engagement in ideal geometry. STEP re-import checks individual B-reps. Bearings, screw threads and motor are simplified. Tool access, real fits, bearing life, cables, robot brackets and structural strength still require physical checks.
