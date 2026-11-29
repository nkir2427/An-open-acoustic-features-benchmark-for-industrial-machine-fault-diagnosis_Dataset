# An Open Acoustic Features Benchmark for Industrial Machine Fault Diagnosis

[![Dataset DOI](https://img.shields.io/badge/Zenodo%20Dataset-10.5281%2Fzenodo.21483473-blue)](https://doi.org/10.5281/zenodo.21483473)
[![Code License: MIT](https://img.shields.io/badge/Code%20License-MIT-green.svg)](LICENSE)
[![Dataset License: CC BY-SA 4.0](https://img.shields.io/badge/Dataset%20License-CC%20BY--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-sa/4.0/)

This repository contains the MATLAB R2024b processing script (`myspectrogram_v1.m`, release `v1.0`) and documentation used to generate the **Raw** and **Low-Pass-Filtered (LPF)** acoustic feature benchmark datasets derived from the public **MIMII Dataset**.

* **Derived Dataset (Zenodo):** [https://zenodo.org/records/21483473](https://zenodo.org/records/21483473) (`DOI: 10.5281/zenodo.21483473`)
* **Source MIMII Audio Dataset (Zenodo):** [https://zenodo.org/records/3384388](https://zenodo.org/records/3384388) (`DOI: 10.5281/zenodo.3384388`)

---

## Dataset Overview

* **Machine categories (4):** `fan`, `pump`, `slider`, `valve`
* **Machine IDs per category (4):** `id_00`, `id_02`, `id_04`, `id_06`
* **SNR conditions (3):** `-6 dB`, `0 dB`, `6 dB`
* **Recordings:** 18,019 unique source recordings x 3 SNR levels = **54,057** recordings per variant (**108,114** total rows across the parallel Raw and LPF CSV datasets).
* **Schema:** 164 acoustic feature columns + 3 metadata columns (`filename`, `duration`, `label`).
* **Class encoding:** `1` = normal, `0` = abnormal. *(Users adopting an anomaly-positive convention can invert the binary label prior to modeling.)*

---

## Repository Structure

```text
An-open-acoustic-features-benchmark-for-industrial-machine-fault-diagnosis_Dataset/
├── LICENSE                 # MIT License (code only)
├── README.md               # Documentation, parameters, and usage instructions
├── Codes
|   └── myspectrogram_v1.m # MATLAB R2024b script for preprocessing, LPF, and 164-feature extraction
|      
├── Data_Analytics        
    ├──Codes/                
    ├──Datasets
    └───Graphs_Images        # Generated figures, spectrograms, and validation plots
    
```

## Technical Validation & Exploratory Analysis (`Data_Analytics/`)

The `Data_Analytics/` directory contains the scripts, sample outputs, and figures used to verify dataset integrity and reproduce the Technical Validation analyses reported in the manuscript:

* `Data_Analytics/Codes/`: Scripts for missing-value/duplicate verification, Pearson correlation diagnostics, and feature-importance sanity checks (MDI and PFI).
* `Data_Analytics/Datasets/`: Sample subsets and intermediate tables used during validation.
* `Data_Analytics/Graphs_Images/`: Generated spectrogram previews and validation plots.


## Signal Processing & Feature Extraction Parameters (`myspectrogram_v1.m`)

| Stage / Parameter | Setting / Value |
| :--- | :--- |
| **Software** | MATLAB R2024b |
| **Sampling rate (fs)** | 16 kHz (16-bit PCM, 10 s duration) |
| **Channel handling** | 8-channel arithmetic mean to mono (`mean(x, 2)`) |
| **Amplitude scaling** | Default `audioread` scaling to `[-1, 1]` |
| **LPF design** | 8th-order Chebyshev Type I IIR (`designfilt('lowpassiir', 'FilterOrder', 8, 'PassbandFrequency', 4000, 'PassbandRipple', 0.2, 'SampleRate', 16000)`) |
| **LPF application** | Causal single-pass (`filter`), default zero initial state |
| **Framing & FFT** | 1024-sample frame (64 ms), 512-sample overlap (50%, 32 ms hop), 1024-point FFT, `buffer(..., 'nodelay')` |
| **STFT spectral descriptors (6)** | Periodic Hamming window (1024); centroid, bandwidth, 85% roll-off (mean & std) |
| **Time-domain descriptors (4)** | RMS energy and ZCR (mean & std) |
| **MFCCs (26)** | Pre-emphasis `[1, -0.97]`, periodic Hamming (1024), 26 triangular Mel bands (0–8 kHz, HTK), `ln(· + eps)`, first 13 DCT coefficients (mean & sample variance) |
| **Log-Mel descriptors (128)** | `melSpectrogram`, periodic Hann (1024), 64 Mel bands (0–8 kHz), `log10(· + eps)` (mean & std) |
| **Numerical stability** | Machine epsilon (`eps`) added to denominators and log arguments |

---

## Feature Units

* `duration`: seconds (s)
* **RMS energy:** dimensionless normalized amplitude (`[-1, 1]`)
* **Zero-Crossing Rate (ZCR):** crossings per sample (dimensionless)
* **Spectral centroid, bandwidth, roll-off:** hertz (Hz)
* **MFCCs & Log-Mel descriptors:** dimensionless logarithmic spectral units
* `label`: binary integer (`1` = normal, `0` = abnormal)

---

## Quick Start: Loading & Regeneration

### 1. Load a CSV File

**Python**
```python
import pandas as pd

df = pd.read_csv("fan_id00_6dB_raw.csv")
print(df.shape)  # (N_samples, 167)
```

**MATLAB**
```matlab
T = readtable("fan_id00_6dB_raw.csv");
head(T)
```

### 2. Verify File Integrity (SHA-256 Checksums)

Download `checksums.sha256` from Zenodo (`10.5281/zenodo.21483473`) into the same directory as the CSV files and run:

```bash
sha256sum -c checksums.sha256
```

### 3. Regenerate the Dataset from Source MIMII Audio

1. Download the 12 MIMII `.zip` archives from [Zenodo (`10.5281/zenodo.3384388`)](https://zenodo.org/records/3384388) and extract them.
2. Open `Codes/myspectrogram_v1.m` in **MATLAB R2024b** (Signal Processing Toolbox & Audio Toolbox required).
3. Update the input/output directory paths at the top of `myspectrogram_v1.m` and run the script.

---

## Usage Note: Preventing Data Leakage

Each underlying machine recording appears across two filtering variants (**Raw** and **LPF**) and three SNR conditions (**-6 dB**, **0 dB**, **6 dB**). When combining multiple CSV files for machine learning, **group train/test splits by source recording identifier** (or machine ID) rather than splitting rows randomly across variants.

---

## Licensing

* **Code (`myspectrogram_v1.m` and scripts in this repository):** Released under the **MIT License** (see [`LICENSE`](LICENSE)).
* **Derived Dataset (CSV files on Zenodo):** Released under **Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)**, inheriting the ShareAlike requirement of the source MIMII dataset (`10.5281/zenodo.3384388`, CC BY-SA 4.0).

---

## Citation

If you use this dataset or code, please cite:

> Kiringoda Arachchige, N. M., Loffredo, R., Jaromin, J., Tomasiello, S., & Woźniak, M. (2026). *An open acoustic features benchmark for industrial machine fault diagnosis* [Dataset]. Zenodo. https://doi.org/10.5281/zenodo.21483473

```bibtex
@misc{KiringodaArachchige2026,
  author    = {Kiringoda Arachchige, N. M. and Loffredo, R. and Jaromin, J. and Tomasiello, S. and Wo{\'z}niak, M.},
  title     = {An open acoustic features benchmark for industrial machine fault diagnosis [Dataset]},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.21483473},
  url       = {[https://doi.org/10.5281/zenodo.21483473](https://doi.org/10.5281/zenodo.21483473)}
}
```





















