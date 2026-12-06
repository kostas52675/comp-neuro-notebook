# comp-neuro-notebook

Exercises and paper reproductions from my learning path in computational neuroscience
(MSc in Cognitive Science, National and Kapodistrian University of Athens).
The code is written by me as part of learning, so some parts are work in progress.

## Contents

| Folder | What it is | Language | Status |
|---|---|---|---|
| [`maturana2020_cusp/`](maturana2020_cusp/) | Cusp catastrophe model of seizure dynamics, after Maturana et al. (2020), *Nature Communications*, "Critical slowing down as a biomarker for seizure susceptibility". Plots the flow ż = f(z) and the bifurcation diagram for different values of the driving parameter k, and animates critical slowing down: the time the system needs to return to its stable state after a small push. | Python | Fig. 1a reproduced; CSD animations added |
| [`simple_differentialEquations/`](simple_differentialEquations/) | Euler's method for a simple first-order differential equation (temperature relaxing toward a fixed value), and how the step size Δt affects the result. | MATLAB | Work in progress |

### Outputs

- `maturana2020_cusp/figures/Figure_1.png`: reproduction of Fig. 1a.
- `maturana2020_cusp/csd_k*.gif`: critical slowing down animations for k = 0, 100, 125, 200.
  As k approaches the bifurcation point, the return time grows.

## How to run

**Python (`maturana2020_cusp/`)**

Requirements: Python 3, `numpy`, `matplotlib`, `pillow` (for saving GIFs).

```
pip install numpy matplotlib pillow
cd maturana2020_cusp
python cuspCatastrophe.py
```

The script shows the figure and saves the animation as `csd_k<k>.gif` in the current folder.

**MATLAB (`simple_differentialEquations/`)**

Open `eulersMethodifferetialEq.m` in MATLAB and press Run.

## License

MIT, see [LICENSE](LICENSE).
