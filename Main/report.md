# EE 134 Final Project Report
- Shuhan Zhang
- 3040795514
- shuhan_zhang@berkeley.edu

# Task 1
- Structure: Single PIN Junction GaAs with AlGaAs Window Layer
- Cell Structure Reference: Chahid, E., et al. (2022). Numerical modeling of pin GaAs solar cell performance. Journal of Ovonic Research, 18(6).
- GaAs Electric Property Reference: http://www.ioffe.ru/SVA/NSM/Semicond/GaAs/basic.html
- GaAs Optical Property Reference: Aspnes, D. E., & Studna, A. A. (1983). Dielectric functions and optical parameters of Si, Ge, GaP, GaAs, GaSb, InP, InAs, and InSb from 1.5 to 6.0 eV. Physical Review B, 27(2), 985–1009. https://doi.org/10.1103/PhysRevB.27.985

## P<sup>+</sup>-Layer (AlGaAs Window)
- Material: Al<sub>0.8</sub>Ga<sub>0.2</sub>As
- Doping Concentration: 2E18
- Purpose: This layer reduces the surface recombination between carrier-generating P layer and the front surface electrode, while allowing photons pass through with a larger bandgap than GaAs.

## P-Layer (Emitter)
- Thickness: 0.2µm
- Doping Concentration: 1E20
- Purpose: This layer act as the emitter region where light enters the cell, creating the P side electrical profile.

## I-Layer (Intrinsic)
- Thickness: 1µm
- Doping Concentration: 0
- Purpose: This layer is an intrinsic region, enhancing cell absorption capacity, creating an internal electric field to improve carrier separation, and preventing recombination at the intersection between P and N regions.

## N-Layer (Base)
- Thickness: 4µm
- Doping Concentration: 4E17
- Purpose: This layer serves as the base of the cell, establishing the electric field across the intrinsic region coorperating with the P layer.

# Task 2
Ohmic contact on both side is desired to minimize series resistance, matching the finite difference mathmatical assumption in the reference (Chahid et al., 2022). To create Ohmic contact, P-type front surface should use metal with Φ<sub>m</sub>>Φ<sub>s</sub>, while N-type back surface should use metal with Φ<sub>m</sub><Φ<sub>s</sub>.

## Front Surface
- Front-Most Layer: AlGaAs Window Layer
- Bandgap: 2.09eV
- Electron Affinity: 3.5eV
- Doping Concentration: 2E18
- Work Function Φ<sub>s</sub>=χ+E<sub>g</sub>-(E<sub>F</sub>-E<sub>v</sub>)=5.56eV
- Metal Selection: Pt(Φ<sub>m</sub>=5.6eV)

## Back Surface
- Back-Most Layer: N Layer
- Bandgap: 2.09eV
- Electron Affinity: 3.5eV
- Doping Concentration: 4E17
- Work Function Φ<sub>s</sub>=χ+E<sub>g</sub>-(E<sub>F</sub>-E<sub>v</sub>)=4.074eV
- Metal Selection: Al(Φ<sub>m</sub>=4.08eV)

# Task 3
![](./BandDiagram.png)
![](./unoptimizedBandDiagram.png)
*Note that the layout in the simulator is symmetric as the hand-drawn band diagram, and the hand-drawn band diagram is out of scale in thickness*

The thermal equilibrium band diagram generated from the simulation relatively matches the pattern in the hand-drawn diagram. Both Ec and Ev rise from N side to P side. However due to the layer thickness difference in the simulator, right most layers have lower resolution and cannot distinguish the AlGaAs window layer and the P emitter layer.

The band discontinuities at the AlGaAs/GaAs interface arise from the differences in electron affinity and bandgap between the two materials, which result in abrupt offsets in the conduction and valence bands—often appearing as 'spikes' or 'notches'—to maintain the continuity of the vacuum level across the junction.

Fermi level would split into 2 Quasi-Fermi levels under illumination:
![](./BandDiagram2.png)

# Task 4
![](./BaseThicknessGraph.png)
- J<sub>sc</sub>: Increase as base thickness increase, until reaching an optimal value. This result matches expectation.
- V<sub>oc</sub>: Remain constant. This is expected as the simulation and assumption in the paper ignores the recombination inside the cell.
- FF: Remain relatively constant. This is expected as FF is independent of base thickness.
- Efficiency: Increase following the increment of J<sub>sc</sub>. η = J<sub>sc</sub>\*V<sub>oc</sub>\*FF/P<sub>in</sub>. Because all factors except J<sub>sc</sub> stays constant, η should follows the increment of J<sub>sc</sub>.

# Task 5
![](./EmitterDopingGraph.png)
- J<sub>sc</sub>: Drop at high doping due to minority carrier lifetime dominated by Auger recombination.
- V<sub>oc</sub>: Drop at high doping due to impurity energy level approach E<sub>c</sub> or E<sub>v</sub>.
- FF: Remain relatively constant. This is expected as FF is independent of base thickness.
- Efficiency: Drop following the drop of J<sub>sc</sub> and V<sub>oc</sub>. η = J<sub>sc</sub>\*V<sub>oc</sub>\*FF/P<sub>in</sub>. Because both J<sub>sc</sub> and V<sub>oc</sub> drops, η should follows the drop.

# Task 6
- Base Thickness: 16μm
- Emitter Doping Concentration: 1E15

Dark Band Diagram:
![](./darkBandDiagram.png)
Illuminated Band Diagram:
![](./illuminatedBandDiagram.png)

# Task 7
![](./IV.png)
- V<sub>oc</sub>=1055mV
- J<sub>sc</sub>=29.33mA/cm²
- FF=88.68%
- Eff=27.43%

# Task 8
![](./darkIV.png)
200 sample points are used in the following measurement.

## Shunt Resistance
R<sub>sh</sub>=dV/dI|<sub>V=0</sub>

Assume 0V to 0.01V is acceptable to measure the slope.

At V=0V, J=29.33020051mA/cm²; at V=0.01V, J=29.33017486mA/cm².

R<sub>sh</sub>=38990 Ω·cm²

## Series Resistance
R<sub>sh</sub>=dV/dI|<sub>I=0</sub>

Assume 0mA to 0.3mA is acceptable to measure the slope.

At J=0mA/cm², V=1.054575788V; at J=0.3mA/cm², V=1.054409662V.

R<sub>s</sub>=0.5538 Ω·cm²

## Ideality Factor
$$n = \frac{q}{kT} \cdot \left[ \frac{dV}{d \ln(I_{sc} - I - \frac{V}{R_{sh}})} \right]$$

Applying the formula above, n=1.01.
![](./EqCircuitDiagram.png)