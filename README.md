# An Open Acoustic Features Benchmark for Industrial Machine Fault Diagnosis

[![Dataset DOI](https://img.shields.io/badge/Zenodo%20Dataset-10.5281%2Fzenodo.21483473-blue)](https://doi.org/10.5281/zenodo.21483473)
[![Code License: MIT](https://img.shields.io/badge/Code%20License-MIT-green.svg)](LICENSE)
[![Dataset License: CC BY-SA 4.0](https://img.shields.io/badge/Dataset%20License-CC%20BY--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-sa/4.0/)

This repository contains the MATLAB R2024b processing script (`extract_acoustic_features.m`, release `v1.0`) and documentation used to generate the **Raw** and **Low-Pass-Filtered (LPF)** acoustic feature benchmark datasets derived from the public **MIMII Dataset**.



* **Derived Dataset (Zenodo):** [https://zenodo.org/records/21483473](https://zenodo.org/records/21483473) (`DOI: 10.5281/zenodo.21483473`)
* **Source MIMII Audio Dataset (Zenodo):** [https://zenodo.org/records/3384388](https://zenodo.org/records/3384388) (`DOI: 10.5281/zenodo.3384388`)

---

## Dataset Overview

* **Machine categories (4):** `fan`, `pump`, `slider`, `valve`
* **Machine IDs per category (4):** `id_00`, `id_02`, `id_04`, `id_06`
* **SNR conditions (3):** `-6 dB`, `0 dB`, `6 dB`
* **Counting convention:**
  - **18,019** unique source recordings (`14,719` normal, `3,300` abnormal)
  - **54,057** SNR-specific variants (`18,019 × 3` SNR levels)
  - **108,114** total tabular rows (`54,057 × 2` Raw and LPF variants) across **96 CSV files** (24 per machine)
*-* **Schema:** 164 acoustic feature columns + 3 metadata columns (`filename`, `duration`, `label`). See [`docs/feature_schema_and_units.csv`](docs/feature_schema_and_units.csv) for all column definitions and units.
*-* **Class encoding:** `1` = normal, `0` = abnormal. *(Users adopting an anomaly-positive convention can invert the binary label prior to modeling.)*
* **Integrity verification:** All 96 CSV files were programmatically verified to contain **0 missing (`NaN`/`Inf`) values** and **0 exact duplicate rows** within any file. Per-file row counts, checks, and SHA-256 checksums are listed in [`docs/file_inventory.csv`](metadata/file_inventory.xlsx) and on Zenodo.


---

## Repository Structure

```text

An-open-acoustic-features-benchmark-for-industrial-machine-fault-diagnosis_Dataset/
├── LICENSE                                         # MIT License (code only)
├── README.md                                       # Documentation, parameters, and usage instructions
├── codes/
│   ├── matlab/
│   │   ├── ├──extract_acoustic_features.m                      # MATLAB R2024b script for preprocessing, LPF, and 164-feature extraction
│   │   └── README.md                               # MATLAB requirements and execution instructions
│   └── python/
│       ├── mdi_pfi_analysis_mimii_data_-6db.ipynb  # MDI & PFI validation (-6 dB)
│       ├── mdi_pfi_analysis_mimii_data_0db.ipynb   # MDI & PFI validation (0 dB)
│       ├── mdi_pfi_analysis_mimii_data_6db.ipynb   # MDI & PFI validation (6 dB)
│       └── README.md                               # Python environment and notebook instructions
├── data/
│   └── sample_data/                                # Lightweight sample CSVs ()
├── docs/
│   ├── feature_schema_and_units.csv                # Full 167-column schema and physical units
│   └── file_inventory.csv                          # 96-file row counts, integrity checks
└── results/
    ├── Feature_importances_using_permutation/      # PFI validation plots and summary outputs
    └── Top_05_features_importance_using_MDI/       # MDI validation plots and summary outputs

    
```

## Technical Validation & Exploratory Analysis

The repository includes the notebooks, lightweight sample data, and summary outputs used to verify dataset integrity and reproduce the Technical Validation analyses reported in the manuscript:

- **`codes/python/`**: Jupyter notebooks for missing-value/duplicate verification, Pearson correlation diagnostics, and feature-importance sanity checks (MDI and PFI) across all three noise levels (`-6 dB`, `0 dB`, and `6 dB`), along with environment setup instructions in [`codes/python/README.md`](codes/python/README.md).
- **`data/sample_data/`**: Lightweight sample CSVs for quick testing and demonstration. *(All 96 full feature CSV files are hosted permanently on [Zenodo](https://zenodo.org/records/21483473).)*
- **`results/`**: Generated validation plots and summary outputs organized into:
  - `results/Feature_importances_using_permutation/` (PFI results)
  - `results/Top_05_features_importance_using_MDI/` (MDI results)


## Signal Processing & Feature Extraction Parameters (`extract_acoustic_features.m`)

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

## Feature Schema & Units (167 Columns)

Each CSV file contains **3 metadata columns** and **164 acoustic features**:

- `filename` (1): string — original MIMII `.wav` filename
- `duration` (1): seconds (`s`) — recording duration
- `label` (1): binary integer (`1` = normal, `0` = abnormal)
- **RMS energy** (2 — `mean`, `std`): dimensionless normalized amplitude (`[-1, 1]`)
- **Zero-Crossing Rate** (2 — `mean`, `std`): crossings per sample (dimensionless)
- **Spectral Centroid, Bandwidth, 85% Roll-off** (6 — `mean`, `std`): hertz (`Hz`)
- **MFCCs** (26 — 13 coefficients, `mean`, `var`): dimensionless logarithmic cepstral units (`ln`)
- **Log-Mel descriptors** (128 — 64 Mel bands, `mean`, `std`): dimensionless logarithmic spectral units (`log10`)

For the complete per-column data dictionary, see [`docs/feature_schema_and_units.csv`](docs/feature_schema_and_units.csv).


---

## Quick Start: Loading & Regeneration

### 1. Load a CSV File

**Python**
```python
import pandas as pd

# Example using a downloaded Zenodo CSV (or a file from data/sample_data/)
df = pd.read_csv("valve_id_00_raw_0db_sample_data.csv")
print(df.shape)  
```

**MATLAB**
```matlab
T = readtable("valve_id_00_raw_0db_sample_data.csv");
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
3. Update the input/output directory paths at the top of `codes/matlab/extract_acoustic_features.m` and run the script.

---

## Usage Note: Preventing Data Leakage

Each underlying machine recording appears across two filtering variants (**Raw** and **LPF**) and three SNR conditions (**-6 dB**, **0 dB**, **6 dB**). When combining multiple CSV files for machine learning, **group train/test splits by source recording identifier** (or machine ID) rather than splitting rows randomly across variants.

---

## Licensing

* **Code (`extract_acoustic_features.m` and scripts in this repository):** Released under the **MIT License** (see [`LICENSE`](LICENSE)).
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





















