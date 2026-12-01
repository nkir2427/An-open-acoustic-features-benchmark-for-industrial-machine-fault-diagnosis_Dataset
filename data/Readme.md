## Datasets

All 96 derived feature CSV files are hosted permanently on Zenodo rather than GitHub:
- **Zenodo Repository:** [https://zenodo.org/records/21483473](https://zenodo.org/records/21483473) (CC BY-SA 4.0)
- **Source Dataset:** Derived from the [MIMII Dataset v1.0](https://zenodo.org/records/3384388) (CC BY-SA 4.0).

### Counting Convention & Structure
To distinguish unique source recordings from derived tabular rows, the dataset follows a three-level structure across 4 machine categories (`fan`, `pump`, `slider`, `valve`) and 4 machine IDs per category:

| Level | Count | Breakdown |
| :--- | :---: | :--- |
| **Unique source recordings** | **18,019** | 14,719 normal (`label = 1`), 3,300 abnormal (`label = 0`) |
| **SNR-specific variants** | **54,057** | 18,019 × 3 noise levels (`-6 dB`, `0 dB`, `6 dB`) |
| **Derived tabular rows** | **108,114** | 54,057 × 2 preprocessing variants (`raw`, `LPF`) across **96 CSV files** (24 per machine) |

### Feature Schema & Units
Each CSV file contains `filename`, `duration` (s), `label` (`1` = normal, `0` = abnormal), and **164 acoustic features**:
- **Time-domain:** RMS (`mean`, `std` — linear normalized amplitude), Zero-Crossing Rate (`mean`, `std` — dimensionless rate).
- **Spectral:** Spectral Centroid, Bandwidth, and Roll-off (`mean`, `std` — Hz).
- **Cepstral:** 13 MFCCs (`mean`, `var` — dimensionless).
- **Time-frequency:** 64 Log-Mel spectrogram bands (`mean`, `std` — log-power / dB).

Full column definitions and units are listed in [`docs/feature_schema_and_units.csv`]([docs/feature_schema_and_units.csv](https://github.com/nkir2427/An-open-acoustic-features-benchmark-for-industrial-machine-fault-diagnosis_Dataset/blob/main/docs/feature_schema_and_units.csv)).

### Integrity Verification & Checksums
All 96 CSV files were programmatically verified to contain **0 missing (`NaN`/`Inf`) values** and **0 exact duplicate rows** within any file (distinct from the 6 intentionally related SNR/preprocessing variants of each source recording). Per-file row counts, integrity checks, and **SHA-256 checksums** are provided in [`metadata/file_inventory.csv`](metadata/file_inventory.csv) and on Zenodo.

### Merging & Leakage Prevention
Machine type, machine ID, SNR level, and preprocessing variant are encoded in the Zenodo folder/file names. When merging multiple CSVs, preserve these attributes and construct a stable recording identifier:
```text
source_recording_id = <machine_type>/<machine_id>/<class>/<filename_stem>#
