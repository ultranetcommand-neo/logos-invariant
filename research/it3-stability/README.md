# Can the 36 IT³ sites stay in place?

**Independent follow-up to [Do the 36 wells have to sit at vertices and edge midpoints?](https://github.com/ultranetcommand-neo/logos-invariant/tree/main/research/it3-four-conditions)**

[Read the final report](IT3_Feedback/IT3_Feedback.pdf) · [Check the proof](IT3_Feedback/PAIRS.md) · [Inspect all 48 cases](IT3_Feedback/cases.csv) · [Inspect all 16,896 roots](IT3_Feedback/roots.csv)

The original study tested whether angular counts identify the arrangement. These seven studies ask what forces could maintain it. A minimum for a probe on a sphere does not guarantee equilibrium of the sources that create the potential. Even a configuration with zero net force can be unstable.

## Main finding

Assume 12 primary masses and 24 secondary masses at the edge midpoints, with the free-site dynamics and harmonic equilibrium field specified in the [proof](IT3_Feedback/PAIRS.md). A perturbation can shift both members of an antipodal pair by the same vector. A wall acting through an even potential exerts opposite forces on them. The resulting 54 independent displacement coordinates include at least one growing mode for every spin axis. This argument does not require a fitted feedback amplitude.

Odd harmonics can act on those displacements. For two deliberately balanced gravitational backgrounds, four spin axes, two sets of harmonics and three illustrative inertia and coupling choices, **all 48 comparisons had growing modes**. The [reflection calculation](IT3_Feedback/MIRROR.md) and [response bounds](IT3_Feedback/BOUND.md) give separate extensions under their stated hypotheses.

The source equations supply a breathing period and an interior wave operator. A mechanical response also needs a traction law, surface inertia and a rule coupling the tensor to the wall. No measured trajectory was fitted. Some demonstrations impose or solve for coefficients to test what would happen if equilibrium were granted. These values are conditional inputs. See the [source equations](IT3_Feedback/RADIAL.md) and [numerical choices](IT3_Feedback/METHODS.md).

## Read in order

| Study | Question | Evidence and limits |
|---|---|---|
| [1. Radius and harmonics](IT3_Verification/README.md) | Do the angular conditions fix containment? | [Mirror geometry and counterexamples](IT3_Verification/IT3_Shell_and_Harmonics.html). Open locally for the interactive version. |
| [2. Field generation](IT3_Response/README.md) | Can the added degree-8 field be generated independently? | [Derivation](IT3_Response/DERIVATION.md) separates a fitted field from a prediction. |
| [3. Coupled sources](IT3_Coupled/README.md) | Can the sites that generate the field remain in place? | [Mechanical tests and alternate interactions](IT3_Coupled/METHODS.md). |
| [4. Rotation](IT3_Rotation/README.md) | Can rotation or phase locking create equilibrium? | [Force residuals and phase conditions](IT3_Rotation/METHODS.md). Eigenvalues at an unbalanced state do not establish stability. |
| [5. Wave stress](IT3_Stress/README.md) | Does averaging restore the required force? | [Calculated quadratic Einstein term and unassigned vacuum terms](IT3_Stress/METHODS.md). |
| [6. Prescribed membrane](IT3_Membrane/README.md) | If force balance is granted, is it stable? | [24 equilibria](IT3_Membrane/balance.csv) and [fixed-field proof](IT3_Membrane/PROOF.md). |
| [7. Moving membrane](IT3_Feedback/README.md) | Does dynamical feedback rescue the sites? | [Field response](IT3_Feedback/exact_response.csv), [paired motion](IT3_Feedback/pair_sector.csv) and [linear time evolution](IT3_Feedback/evolution.csv). |

## Reproduce

From this folder, run the quick check offline with standard-library Python 3.11 or newer.

~~~sh
python check.py
~~~

It validates the seven saved manifests and shared inputs, recounts growth from both archived spectra and checks the recorded paired-mode gaps and full radial root brackets. To recompute the final study in a temporary directory, use Python 3.12 with the pinned dependencies.

~~~sh
python -m pip install -r IT3_Feedback/requirements.txt
python check.py --replay-feedback
~~~

The second command starts with code and the two historical inputs, then compares the rebuilt growth counts and rates with the saved cases. The other studies have their own reproduction commands. The first two use a C++17 compiler. Use disposable copies for individual replays because some scripts overwrite generated data.

## Scope and next question

These studies address a specified point-mass model. They do not establish a physical detection, exclude all possible IT³ field theories, or determine stability of extrema of a continuous field. A separate continuum test would need an evolution equation for Q, a definition of a site as a field observable, and a boundary law. Specify those inputs and the instability criterion before simulating the next model. Keep that proposal separate from completed results.
