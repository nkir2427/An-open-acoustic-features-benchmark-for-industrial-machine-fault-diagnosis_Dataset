# Python Technical Validation Notebooks

This directory contains the Jupyter notebooks used to conduct the Technical Validation analyses of the MIMII acoustic feature benchmark, including:

- Mean Decrease in Impurity (MDI).
- Permutation Feature Importance (PFI).
- Feature-family selection frequency analysis.
- Pearson correlation analysis.
- Quantitative feature redundancy assessment.
- Comparative analysis of Raw and Low-Pass Filtered (LPF) datasets.

The MDI and PFI implementations are adapted from the [scikit-learn forest importances protocol](https://scikit-learn.org/stable/auto_examples/ensemble/plot_forest_importances.html).

For full dataset details, feature units, and licensing, see the  [main README](../../../README.md)

## Notebooks

| Notebook | Analysis | SNR Condition |
| :--- | :--- | :--- |
| `mdi_pfi_analysis_mimii_data_6db.ipynb` | MDI & PFI | +6 dB |
| `mdi_pfi_analysis_mimii_data_0db.ipynb` | MDI & PFI | 0 dB |
| `mdi_pfi_analysis_mimii_data_-6db.ipynb` | MDI & PFI | −6 dB |
| `mimii_rf_pfi_analysis.ipynb` | RF-based PFI, feature-family selection frequencies, baseline performance and Raw–LPF comparison | −6, 0, +6 dB |
| `Pearson_Correlation_Analysis_Raw_LPF.ipynb` | Comparative Pearson correlation heatmaps | −6, 0, +6 dB |
| `pearson_correlation_analysis_all_machines.ipynb` | Quantitative Pearson correlation and feature redundancy assessment across all machine categories | −6, 0, +6 dB |

## Analysis Description

### Feature Importance Analysis (MDI & PFI)

Examines the relevance of acoustic features to machine condition classification using Random Forest (RF) and Support Vector Machine (SVM) classifiers.

- MDI: Random Forest classifier.
- PFI: Random Forest and SVM classifiers, where implemented.
- Train/test split: 75%/25%, stratified by class labels.
- PFI calculated using held-out test datasets.
- Permutation repetitions: 10.
- Train/test split random state: 42.
- Permutation random state: 42.
- Random Forest random state: 0 in the inspected RF implementations.

### Comprehensive Random Forest PFI Analysis

The `mimii_rf_pfi_analysis.ipynb` notebook extends the feature importance analysis across all machine categories, machine IDs, SNR levels, and preprocessing conditions.

- Machine categories: Fan, Pump, Slider, and Valve.
- Machine IDs: ID_00, ID_02, ID_04, and ID_06.
- SNR conditions: −6 dB, 0 dB, and +6 dB.
- Preprocessing conditions: Raw and LPF.
- Identical recording-level train/test partitions for corresponding Raw and LPF datasets.
- Balanced accuracy as the PFI evaluation metric.
- Feature importance reported as Mean Balanced Accuracy Decrease (MBAD).
- Standard deviation across 10 permutation repetitions.
- Unshuffled baseline accuracy and balanced accuracy.
- Identification of positive, zero, and negative feature importance scores.
- Paired quantitative comparison of Raw and LPF classification performance.

### Feature-Family Selection Frequency Analysis

Examines the representation of different acoustic feature families among the five highest-ranked PFI features.

The acoustic features are grouped into five families:

- Log-Mel features.
- Mel-Frequency Cepstral Coefficients (MFCCs).
- Root Mean Square (RMS).
- Spectral features.
- Zero-Crossing Rate (ZCR).

For each machine category and preprocessing condition, the five highest-ranked features are collected across four machine IDs and three SNR conditions, resulting in 60 feature occurrences.

The selection frequency of each feature family is calculated as the percentage of its occurrences among these 60 selections.

The resulting distributions are compared with the feature-family proportions of the complete 164-dimensional feature set.

### Pearson Correlation Analysis

Examines inter-feature relationships and potential redundancy among acoustic descriptors in the Raw and Low-Pass Filtered (LPF) datasets.

The comparative correlation heatmap notebook includes:

- Pairwise Pearson correlation coefficients.
- Correlation matrices averaged across four machine IDs.
- Feature selection based on absolute correlation coefficients.
- Reference condition: Raw fan dataset at 0 dB SNR.
- Fixed reference features and ordering across all six panels.
- Common colour scale ranging from −1 to +1.
- Individual and combined correlation heatmaps.

### Quantitative Feature Redundancy Assessment

The `pearson_correlation_analysis_all_machines.ipynb` notebook extends the Pearson correlation analysis across all machine categories, machine IDs, SNR conditions, and preprocessing conditions.

The following statistical measures are calculated:

- Mean absolute Pearson correlation coefficient.
- Median absolute Pearson correlation coefficient.
- Percentage of strongly correlated feature pairs (|r| ≥ 0.70).
- Percentage of very strongly correlated feature pairs (|r| ≥ 0.90).

Only unique feature pairs are considered. Self-correlations and undefined correlation coefficients are excluded from the calculations.

The notebook generates dataset-level, machine-wise, and SNR-wise summaries to support quantitative comparisons of feature redundancy between Raw and LPF datasets.

## Setup & Usage

1. **Download the dataset:** Download the 96 feature CSV files from [Zenodo (`10.5281/zenodo.24686698`)](https://zenodo.org/records/24686698) or use the lightweight test files in `../../data/sample_data/`.

2. **Install dependencies:**

   ```bash
   pip install pandas numpy scikit-learn matplotlib seaborn jupyter
   ```

3. **Configure dataset paths:** Update the input, output, and utility module paths in the selected notebook to match your local directory structure.

4. **Shared utilities:** Ensure that the shared `common.py` module is accessible to notebooks that use common dataset-loading functions and acoustic feature definitions.

5. **Run the notebook:** Execute the notebook cells sequentially to reproduce the corresponding technical validation analysis.

The complete dataset is required to reproduce the comprehensive analyses across all 96 dataset configurations.

## Generated Outputs

### Feature Importance Outputs

- MDI and PFI feature importance scores and visualizations.
- Top five ranked acoustic features.
- Permutation importance means and standard deviations.
- Feature-family selection frequency summaries.
- Full feature-set baseline distributions.
- Unshuffled baseline accuracy and balanced accuracy tables.
- Raw–LPF balanced accuracy comparisons.
- Train/test split membership records.
- Feature importance diagnostic reports.

### Pearson Correlation Outputs

- Pearson correlation matrices.
- Top five correlated feature pairs.
- Selected reference acoustic features.
- Individual and combined Raw–LPF correlation heatmaps.
- Quantitative feature redundancy summaries.
- Machine-wise and SNR-wise correlation summaries.
- Comparative feature redundancy visualizations.

Depending on the notebook, numerical results are exported as CSV files, while selected figures are exported in PNG and PDF formats.

## Reproducibility

Fixed random states are used for data splitting, Random Forest model fitting, and permutation feature importance calculations in the corresponding implementations.

For paired Raw–LPF comparisons, identical recording-level train/test partitions are used to minimize differences caused by data partitioning.

The comprehensive RF-based PFI analysis uses balanced accuracy to account for the class imbalance between normal and abnormal recordings.

## Interpretation

MDI and PFI characterize the relevance of acoustic features under the selected classification models and evaluation conditions. Feature importance scores are model-dependent and should not be interpreted as universal measures of feature relevance.

Pearson correlation analysis characterizes inter-feature relationships and potential redundancy. Strong correlations alone do not establish feature extraction effectiveness, noise robustness, or noise reduction.

The quantitative Raw–LPF comparisons provide complementary evidence regarding differences in feature redundancy and classification performance under the investigated conditions.

These analyses are intended to support dataset characterization and technical validation rather than establish a definitive machine fault classification benchmark.
