# Noncoherent MIMO in the FR3 Upper Mid-Band Using Grassmannian Signaling

This repository accompanies the manuscript

> Á. Pendás-Recondo, E. Pendás-Recondo, Á. F. Vaquero, M. R. Pino and J. A. López-Fernández, “Noncoherent MIMO in the FR3 Upper Mid-Band Using Grassmannian Signaling: Prototype and Experimental Evaluation,” [arXiv:2610.08056](https://arxiv.org/abs/2610.08056), Oct. 2026. DOI [10.48550/arXiv.2610.08056](https://doi.org/10.48550/arXiv.2610.08056).

The prototype transmits a Grassmannian codeword over four OFDM time slots using two transmit and two receive antennas. The receiver selects a codeword without estimating the channel matrix.

[![Three labeled photos showing the transmit and receive antennas, USRPs, OctoClock, power supply, amplifiers, local oscillator, waveguide filters, mixers and power splitter.](assets/prototype.jpg)](assets/prototype.jpg)

*Figure 5. The 15 GHz prototype at the University of Oviedo. From left to right, the complete setup, the radios and timing equipment, and the frequency conversion hardware.*

The MATLAB simulations and the SDR prototype use the Grassmannian constellations presented in

> Á. Pendás-Recondo and E. Pendás-Recondo, “[A Structured Family of Grassmannian Constellations via Geodesic Mapping for MIMO Noncoherent Communications](https://ieeexplore.ieee.org/document/11639612/),” *IEEE Transactions on Wireless Communications*, vol. 25, pp. 21089–21104, 2026.

| Goal | Start here | Requirements |
|---|---|---|
| Reproduce the symbol error rate curves in Figures 1 and 2 | [MATLAB simulations](MATLAB/README.md) | MATLAB R2020b or later |
| Run the two- or sixteen-point prototype and the Doppler experiment | [SDR implementation](SDR/README.md) | GNU Radio 3.9, both included modules, UHD and USRP hardware |

## MATLAB

Open [MATLAB](MATLAB/) and run `fig1` for phase drift under Rayleigh fading or `fig2` for Rician fading. Each script generates its own Monte Carlo samples. The constellation files are included.

## SDR

The [SDR folder](SDR/) contains five GNU Radio Companion flowgraphs, their generated Python scripts and the source for [gr-grass](SDR/gr-grass/) and [gr-demonstrator](SDR/gr-demonstrator/). Review the [radio settings](SDR/README.md#radio-settings) before running a flowgraph. The prototype uses an external frequency conversion stage to reach 15 GHz.
