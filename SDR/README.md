# GNU Radio prototype

[![GrassC Tx maps payload bits to two antenna paths. Each path separates four time slots, groups 56 samples per slot and multiplexes the four vectors.](grass-l16-tx.svg)](Grass_L16.grc)

*Transmitter excerpt redrawn from [Grass_L16.grc](Grass_L16.grc). Each antenna path groups the symbols for 56 active subcarriers in each of four OFDM time slots.*

Each row links an editable GNU Radio Companion flowgraph and its generated Python script. All five configurations use two transmit and two receive channels on USRP hardware, including the Rayleigh experiments.

| Experiment | L | Flowgraph | Python | Sample rate |
|---|---:|---|---|---:|
| Radio link | 2 | [Grass_L2](Grass_L2.grc) | [Run](Grass_L2.py) | 5 MS/s |
| Radio link | 16 | [Grass_L16](Grass_L16.grc) | [Run](Grass_L16.py) | 2 MS/s |
| Rayleigh | 2 | [Grass_Rayleigh_L2](Grass_Rayleigh_L2.grc) | [Run](Grass_Rayleigh_L2.py) | 2 MS/s |
| Rayleigh | 16 | [Grass_Rayleigh_L16](Grass_Rayleigh_L16.grc) | [Run](Grass_Rayleigh_L16.py) | 2 MS/s |
| Rayleigh with a controlled frequency offset | 16 | [Grass_Rayleigh_L16_Doppler](Grass_Rayleigh_L16_Doppler.grc) | [Run](Grass_Rayleigh_L16_Doppler.py) | 5 MS/s |

## Install the two modules

The Python files were generated with GNU Radio 3.9.0.0. Use a matching Linux installation with GNU Radio Companion, GNU Radio development files, UHD, Qt GUI, Python 3, NumPy, PyQt5, SIP, CMake, pybind11 and a C++ compiler. Build both modules in the same environment as GNU Radio.

From this directory, run the following in a Bash shell with a system installation of GNU Radio.

```bash
set -e
for module in gr-grass gr-demonstrator; do
    cmake -S "$module" -B "$module/build" -DCMAKE_BUILD_TYPE=Release
    cmake --build "$module/build" --parallel
    sudo cmake --install "$module/build"
done
sudo ldconfig
python3 -c 'from grass import grassc_tx, grassc_rx, samp_sync; from demonstrator import crc32_check'
```

If GNU Radio is installed in a custom prefix, pass its installation path with `-DCMAKE_INSTALL_PREFIX=...` when configuring each module. Ensure Python and GNU Radio Companion can find the installed bindings and block definitions. Restart Companion after installation.

[gr-grass](gr-grass/) implements the Grassmannian transmitter, receiver and sample synchronization. The transmitter and receiver use codebooks defined in the C++ sources. Editing a MATLAB constellation does not update the SDR codebooks. [gr-demonstrator](gr-demonstrator/) supplies the CRC32 check block and is copied from [dualpolrsma](https://github.com/alvpr/dualpolrsma/tree/927459595210cc301052ef62a4f8e5be8f25a3ec/SDR/gr-demonstrator).

## Radio settings

1. Open a flowgraph in GNU Radio Companion, for example `gnuradio-companion Grass_L2.grc`.
2. Set the UHD USRP Source (receiver, default `192.168.10.2`) and Sink (transmitter, default `192.168.10.3`) to match your hardware. Check both channels, gains, sample rate and RF connections before transmitting.
3. The radios are tuned to 3 GHz. The paper uses external frequency conversion for the 15 GHz link. The sample rates above are the saved defaults. Use 5 MS/s with a 64-point FFT for the paper’s 78.125 kHz subcarrier spacing.
4. Generate and run the flowgraph after editing it. If the saved settings already match your setup, you can run the corresponding Python file directly, for example `python3 Grass_L2.py`. Regenerating a flowgraph replaces its Python file.

## Doppler experiment

Set the same normalized frequency offset in **both** Channel Model blocks of [the Doppler flowgraph](Grass_Rayleigh_L16_Doppler.grc). Divide the desired offset in hertz by the sample rate in samples per second.

| Frequency offset at 5 MS/s | Value in each block |
|---|---:|
| 3.5 kHz, design limit in Section V-C | 0.0007 |
| 50 kHz, large-offset test in Section V-C | 0.0100 |
| 75 kHz, saved flowgraph default | 0.0150 |

The flowgraph applies a common frequency shift to both transmit chains. Figure 1 in MATLAB models a phase increment between time slots, whereas the SDR experiment also includes the effects of frequency synchronization and intercarrier interference.
