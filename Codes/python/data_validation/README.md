# Dataset Validation and Reuse

Python scripts for validating the MIMII-derived acoustic feature dataset (96 CSV files, 164 features per file). Labels: `1` = normal, `0` = abnormal.

## Setup

Download and extract the [dataset](https://doi.org/10.5281/zenodo.21483473). From the script directory, install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

Replace `DATA_ROOT` with the extracted dataset directory and `PATH_TO_FEATURE_CSV` with an individual feature CSV path.

```bash
python check_missing_values.py "DATA_ROOT"
python check_duplicate_records.py "DATA_ROOT"
python generate_file_inventory.py "DATA_ROOT"
python generate_checksums.py "DATA_ROOT"
python verify_checksums.py "DATA_ROOT" checksums.sha256
python load_dataset_example.py "PATH_TO_FEATURE_CSV"
```

Alternatively, use `dataset_quality_validation.ipynb` and configure the local paths.

## Generated reports

| File | Description |
| --- | --- |
| `missing_values_report.csv` | Missing and invalid value assessment |
| `duplicate_records_report.csv` | Exact duplicate rows and identical feature vectors |
| `candidate_recording_coverage.csv` | Candidate recording variant coverage |
| `file_inventory.csv` | Per-file metadata, class counts, missing values, duplicates and SHA-256 |
| `checksums.sha256` | Integrity manifest for feature CSV files |

The shared loader (`common.py`) validates column names and standardizes column order in memory without modifying source files. Inventory missing-value counts refer to pandas-recognized missing cells; duplicate counts refer to exact rows within each file, excluding the first occurrence. Inspect the reports before drawing conclusions. Verify downloaded files against the published checksum manifest.

## Leakage prevention

Keep related SNR and raw/LPF variants in the same split. Only after independently verifying source-recording linkage, run:

```bash
python grouped_data_splitting.py "DATA_ROOT" --verified-source-linkage
```

The grouped-splitting example is optional. For acoustic feature regeneration, use the accompanying MATLAB code.
