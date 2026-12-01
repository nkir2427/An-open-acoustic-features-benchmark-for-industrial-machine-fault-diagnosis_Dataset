# Python Technical Validation Notebooks (MDI & PFI)

This directory contains the Jupyter notebooks used to run the Technical Validation feature-importance analyses (Mean Decrease in Impurity [MDI] and Permutation Feature Importance [PFI]) on the MIMII acoustic feature benchmark, adapted from the [scikit-learn forest importances protocol](https://scikit-learn.org/stable/auto_examples/ensemble/plot_forest_importances.html).

For full dataset details, feature units, and licensing, see the [main README](../../README.md).

## Notebooks

| Notebook | SNR Condition | Noise Level |
| :--- | :---: | :--- |
| `mdi_pfi_analysis_mimii_data_6db.ipynb` | `6 dB` | Low noise (highest SNR) |
| `mdi_pfi_analysis_mimii_data_0db.ipynb` | `0 dB` | Moderate noise (equal signal & noise power) |
| `mdi_pfi_analysis_mimii_data_-6db.ipynb` | `-6 dB` | High noise (lowest SNR) |

## Setup & Usage

1. **Download the dataset:** Download the 96 feature CSV files from [Zenodo (`10.5281/zenodo.21483473`)](https://zenodo.org/records/21483473) (or use the lightweight test files in `../../data/sample_data/`).
2. **Install dependencies:**

   ```bash
   pip install pandas numpy scikit-learn matplotlib jupyter