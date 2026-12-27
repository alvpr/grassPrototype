# MATLAB simulations

Set this folder as the MATLAB current folder. Run either script independently.

| Command | Experiment | Parameters |
|---|---|---|
| [`fig1`](fig1.m) | Figure 1, Rayleigh fading with a phase increment per time slot, Eq. (4) | L = 4 and 16, phase increments of 0°, 10°, 15° and 20° |
| [`fig2`](fig2.m) | Figure 2, Rician fading, Eq. (5) | L = 16, K = −∞, 0, 3, 6 and 20 dB. The first case is Rayleigh fading. |

Each trial transmits one uniformly selected codeword. The receiver selects the candidate with the largest projected energy. The scripts leave `SER`, `errors`, `blocks` and `snrDB` in the workspace. Save them before running the next script if you want to keep both experiments.

- Figure 1 indexes `SER` by constellation size, phase increment and SNR, in that order. The circles represent L = 4, as specified by the manuscript caption and text. The supplied manuscript legend labels them L = 2.
- Figure 2 indexes `SER` by K-factor and SNR. The line-of-sight channel uses parallel arrays 20 m apart with 4 cm antenna spacing.

## Changing the experiment

To compare all three constellations in Figure 1, set `sizes = [2 4 16]` and `markers = 'sov'` in [fig1.m](fig1.m). Each MAT file stores one 4 × 2 matrix per codeword in the third dimension. For L = 2 the detector compares energy in two disjoint pairs of time slots, so the four phase curves should overlap within Monte Carlo variability.

Each script uses a fixed random seed. Adjust `minBlocks`, `targetErrors` and `maxBlocks` to change the simulation budget. Rare errors can require up to 50 million blocks per point. A zero count means no errors were observed. Unsimulated points are stored as `NaN`.
