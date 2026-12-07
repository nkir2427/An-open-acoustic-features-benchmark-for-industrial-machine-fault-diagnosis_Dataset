# Python Technical Validation Notebooks

This directory contains the Jupyter notebooks used to conduct the Technical Validation analyses of the MIMII acoustic feature benchmark, including:

- Mean Decrease in Impurity (MDI)
- Permutation Feature Importance (PFI)
- Pearson Correlation Analysis

The MDI and PFI implementations are adapted from the 
[scikit-learn forest importances protocol](https://scikit-learn.org/stable/auto_examples/ensemble/plot_forest_importances.html).

For full dataset details, feature units, and licensing, see the 
[main README](../../README.md).

## Notebooks

| Notebook | Analysis | SNR Condition |
| :--- | :--- | :--- |
| `mdi_pfi_analysis_mimii_data_6db.ipynb` | MDI & PFI | +6 dB |
| `mdi_pfi_analysis_mimii_data_0db.ipynb` | MDI & PFI | 0 dB |
| `mdi_pfi_analysis_mimii_data_-6db.ipynb` | MDI & PFI | -6 dB |
| `Pearson_Correlation_Analysis_Raw_LPF.ipynb` | Pearson correlation | -6, 0, +6 dB |

## Analysis Description

### Feature Importance Analysis (MDI & PFI)

Evaluates the relevance of acoustic features to machine condition classification using Random Forest (RF) and Support Vector Machine (SVM) classifiers.

- MDI: Random Forest classifier.
- PFI: Random Forest and SVM classifiers.
- Train/test split: 75%/25%, stratified by class labels.
- Permutation repetitions: 10.
- Random seed: 42.

### Pearson Correlation Analysis

Examines inter-feature relationships and potential redundancy among acoustic descriptors in the raw and low-pass filtered (LPF) datasets.

- Pairwise Pearson correlation coefficients.
- Feature selection based on absolute correlation coefficients.
- Reference condition: raw fan dataset at 0 dB SNR.
- Fixed reference features and ordering across all six panels.
- Common colour scale ranging from -1 to +1.
- Individual and combined correlation heatmaps.

## Setup & Usage

1. **Download the dataset:** Download the 96 feature CSV files    from [Zenodo (`10.5281/zenodo.21483473`)](https://zenodo.org/records/21483473) or use the lightweight test files in `../../data/sample_data/`.

2. **Install dependencies:**

   ```bash
   pip install pandas numpy scikit-learn matplotlib seaborn jupyter
   ```

3. **Configure dataset paths:** Update the input and output paths 
   in the selected notebook to match your local directory structure.

4. **Run the notebook:** Execute the notebook cells sequentially 
   to reproduce the corresponding technical validation analysis.

## Generated Outputs

- MDI and PFI feature importance scores and visualizations.
- Pearson correlation matrices.
- Top five correlated feature pairs.
- Selected reference acoustic features.
- Individual and combined Raw/LPF correlation heatmaps.

## Interpretation

Pearson correlation analysis characterizes inter-feature relationships and potential redundancy. Strong correlations alone do not establish feature extraction effectiveness, noise robustness, or noise reduction.
