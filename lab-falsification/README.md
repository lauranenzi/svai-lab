# Falsification of an adaptive cruise control — example code for the projects

**998MG Safe and Verified AI — 2026/27 · Università degli Studi di Trieste**

This example was not presented in class. It is a working starting point for the projects on
runtime verification (R1 in the list of projects): read it, run it, and change it.

A lead vehicle follows a speed profile; an ego vehicle follows it with an adaptive cruise control (ACC).
The requirement is **no collision**: the distance between the two vehicles stays positive,
in STL `always (ad > 0)`. PSY-TaLiRo searches the speed profile of the lead vehicle (three switching
times and three speeds) for a trace that violates the requirement, by minimising its robustness.

The same search is run on two controllers:

- a **rule-based ACC** (PI on the speed and the distance, emergency braking when the time to collision is short);
- a **neural network** trained to imitate it on simulated data.

| Script | What it does |
|---|---|
| `0_lead_dynamics.py` | the lead vehicle alone: a driver (PI) tracks a piecewise-constant speed profile |
| `1_ACC.py` | lead and ego vehicle, the ego controlled by the rule-based ACC |
| `2_falsification_ACC.py` | falsification of the rule-based ACC with PSY-TaLiRo (dual annealing) |
| `3_train_NN_controller.py` | collects simulations of the rule-based ACC and trains the network (overwrites `model.pth`) |
| `4_NN_controller.py` | lead and ego vehicle, the ego controlled by the network |
| `5_falsification_NN_controller.py` | falsification of the network controller |
| `elements.py` | vehicle dynamics, driver, speed profile, rule-based ACC, network |
| `model.pth` | the trained network, so that scripts 4 and 5 run without script 3 |

The network takes five inputs, in this order: actual distance, desired distance, ego speed,
lead speed, time to collision (capped at 10 s). It returns throttle and brake in [0, 1].

The code comes from the repository of the 2025 edition,
[LogArtLab/2025-teaching-SVAI](https://github.com/LogArtLab/2025-teaching-SVAI) (folder `falsification`).

## Setup (5 minutes)

1. **Python 3.10, 3.11 or 3.12** (`python3 --version`).
2. Open a terminal **inside this folder**.
3. **Create and activate a virtual environment**, then install the packages:

   macOS / Linux:
   ```
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
   Windows (PowerShell):
   ```
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
4. **Check that it works**:
   ```
   python check_setup.py
   ```
   It must end with `All good`.
5. **Run the scripts in order**, e.g. `python 1_ACC.py`. Scripts 0, 1 and 4 open a plot;
   scripts 2 and 5 print the lowest robustness found (negative = falsified) and the speed profile
   that produced it. Each falsification takes a few seconds.

## PSY-TaLiRo version

The scripts use the API of **PSY-TaLiRo 1.0.0** (`from staliro import staliro, TestOptions`,
`staliro.models.blackbox`), which is pinned in `requirements.txt`. Versions 2.x and 3.x changed the
API and these scripts do not run with them. The documentation and more examples are at
https://github.com/cpslab-asu/psy-taliro.

## Common problems

- `ModuleNotFoundError`: the environment is not active, or the packages are not installed.
- `ImportError: cannot import name 'blackbox'`: a newer PSY-TaLiRo is installed; run
  `pip install psy-taliro==1.0.0`.
- Installation of PSY-TaLiRo fails with Python 3.13: use Python 3.12 or older.
