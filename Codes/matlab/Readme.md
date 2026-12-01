# MATLAB Feature Extraction Pipeline (`extract_acoustic_features.m`)

## Overview

## Overview

`extract_acoustic_features.m` processes folders of `.wav` recordings from the [MIMII Dataset v1.0](https://zenodo.org/records/3384388) (`fan`, `pump`, `slider`, `valve`) and generates:

- **Spectrogram images** (Raw and 4 kHz Low-Pass Filtered)
- **Full flattened spectrogram CSV files**
- **Full feature pipeline CSV files**
- **Model-ready selected feature CSV files** (164 acoustic features + 3 metadata columns, corresponding to the 96 benchmark CSVs hosted on [Zenodo](https://zenodo.org/records/21483473))

For full dataset counts, physical units, and leakage-prevention guidelines, see the [main README](../../README.md) and [`docs/feature_schema_and_units.csv`](../../docs/feature_schema_and_units.csv).

---

## Requirements

- **MATLAB R2024b** (or compatible release)
- **Signal Processing Toolbox**
- **Audio Toolbox** (for `melSpectrogram`)
---

## Outputs Generated

Running `extract_acoustic_features.m` creates four sets of outputs in `outRoot`:

- **Spectrogram PNGs** (`spectrograms_raw/`, `spectrograms_lpf/`): Visual previews (`####_<filename>_spec_{raw|lpf}.png`).
- **Full Spectrogram CSVs** (`<machine>_spectrogram_{raw|lpf}_full.csv`): Flattened spectrogram bins *(large intermediate files, not hosted on Zenodo)*.
- **Full Pipeline CSVs** (`<machine>_features_pipeline_{raw|lpf}.csv`): Unfiltered feature tables.
- **Selected Feature CSVs** (`<machine>_features_pipeline_{raw|lpf}_selected.csv`): **Model-ready 167-column benchmark files** (the 96 CSVs hosted on Zenodo).

---

---

## How It Works

For each `.wav` file:

1. Load and convert to mono
2. Apply low-pass filter (4 kHz cutoff)
3. Compute spectrogram (1024 window, 512 overlap)
4. Save RAW and LPF spectrogram images
5. Extract:
   - Time-domain features
   - Spectral features
   - MFCC features
   - Log-mel features
6. Save structured CSV files

---

## Configuration

Edit these paths at the top of the script:

```matlab
rootFolder = 'D:\path\to\wav_files';
outRoot    = 'D:\path\to\output';
```

- `rootFolder` must contain `.wav` files.
- `outRoot` will be created automatically if it does not exist.
- Label is automatically inferred from the folder name.

other than above main paths,have to change file names according to the datasets name,

```matlab
writetable(TspecRaw, fullfile(outRoot,'fan_spectrogram_raw_full.csv'));  %fan need to replace according to the data set name ,example pump data set --> pump_spectrogram_raw_full.csv
writetable(TspecLPF, fullfile(outRoot,'fan_spectrogram_lpf_full.csv'));  %fan need to replace according to the data set name ,example pump data set --> pump_spectrogram_lpf_full.csv


writetable(Traw, fullfile(outRoot,'fan_features_pipeline_raw.csv'));   % fan need to replace according to the data set name ,example pump data set --> pump_features_pipeline_raw.csv 
writetable(Tlpf, fullfile(outRoot,'fan_features_pipeline_lpf.csv'));   % fan need to replace according to the data set name ,example pump data set --> pump_features_pipeline_lpf.csv 


writetable(Traw(:,cols), fullfile(outRoot,'fan_features_pipeline_raw_selected.csv'));     %fan need to replace according to the data set name ,example pump data set --> pump_features_pipeline_raw_selected.csv 
writetable(Tlpf(:,cols), fullfile(outRoot,'fan_features_pipeline_lpf_selected.csv'));     % fan need to replace according to the data set name ,example pump data set --> pump_features_pipeline_raw_selected.csv 


```

---

## Parameters (Default)

| Parameter | Value |
|-----------|--------|
| Window length | 1024 |
| Overlap | 512 |
| FFT length | 1024 |
| MFCC count | 13 |
| Mel bands | 64 |
| Low-pass cutoff | 4000 Hz |

---

## Running the Script

1. Open MATLAB
2. Set folder paths
3. Run the script

If successful, you will see:

```
✅ ALL FILES GENERATED SUCCESSFULLY
```

---
## Expected Input Directory Structure

`extract_acoustic_features.m` infers the binary label (`1` = normal, `0` = abnormal) from the subfolder name:

```text
rootFolder/
└── pump/
    └── id_06/
        ├── 1/          # normal .wav files (or normal/, matching your script)
        └── 0/          # abnormal .wav files (or abnormal/, matching your script)

---

## Notes

- **Sampling rate:** MIMII v1.0 recordings are sampled at 16 kHz. If adapting `extract_acoustic_features.m` to audio with a different sampling rate, update `'SampleRate'` in the LPF `designfilt` call.
- **File size:** Full flattened spectrogram CSVs (`*_spectrogram_*_full.csv`) are very large and are not hosted on Zenodo.
- **Modeling:** Use the selected feature CSVs (`*_features_pipeline_*_selected.csv`) for machine learning experiments—these correspond to the 96 benchmark files on Zenodo.

---

## License

- **Code:** Released under the **MIT License** (see [`LICENSE`](../../LICENSE)).

---
