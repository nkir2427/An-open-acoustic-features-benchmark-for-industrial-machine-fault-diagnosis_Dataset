# Audio Spectrogram & Feature Extraction Pipeline (RAW + LPF)

## Overview

This MATLAB script processes a folder of `.wav` files and automatically generates:

- Spectrogram images (RAW and Low-Pass Filtered versions)
- Full flattened spectrogram CSV files
- Machine learning feature pipeline CSV files
- Selected-column feature CSV files (model-ready)

This pipeline is designed for audio-feature extraction in MIMII datasets:
- Pump 
- Fan 
- Valve
- Slide trails

---

## Features Extracted

For each WAV file, the script computes:

### Time-Domain Features
- RMS (mean, std)
- Zero Crossing Rate (mean, std)

### Spectral Features
- Spectral Centroid (mean, std)
- Spectral Bandwidth (mean, std)
- Spectral Rolloff (mean, std)

### MFCC Features
- 13 MFCC coefficients
- Mean and variance of each coefficient

### Log-Mel Features
- 64 Mel bands
- Mean and standard deviation per band

---

## Outputs Generated

### 1️⃣ Spectrogram Images
Saved in:
```
spectrograms_raw/
spectrograms_lpf/
```

Format:
```
####_<filename>_spec_raw.png
####_<filename>_spec_lpf.png
```

---

### 2️⃣ Full Spectrogram CSV Files

These contain:
- Metadata columns
- All spectrogram bins flattened into a single row

Files:
```
*datasetname*_spectrogram_raw_full.csv   ---> fan_spectrogram_raw_full.csv
*datasetname*_spectrogram_lpf_full.csv   ---> fan_spectrogram_lpf_full.csv
```

---

### 3️⃣ Feature Pipeline CSV Files (Full Feature Set)

Files:
```
*datasetname*_features_pipeline_raw.csv  ---> fan_features_pipeline_raw.csv
*datasetname*_features_pipeline_lpf.csv  ---> fan_features_pipeline_lpf.csv
```

Columns include:
- filename
- duration
- label
- RMS stats
- ZCR stats
- Spectral stats
- MFCC mean/variance
- Log-mel mean/std

---

### 4️⃣ Selected Feature CSV Files (Model-Ready)

Files:
```
*datasetname*_features_pipeline_raw_selected.csv ---> fan_features_pipeline_raw_selected.csv
*datasetname*_features_pipeline_lpf_selected.csv ---> fan_features_pipeline_lpf_selected.csv
```

These contain only essential columns for ML modeling.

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

## Requirements

MATLAB toolboxes required:

- Signal Processing Toolbox
- Audio Toolbox (for `melSpectrogram`)

If `melSpectrogram` is unavailable, replace it with a custom implementation.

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

## Directory Structure Example

```
dataset/
│
├── pump/
│   ├── id_06/
│   │   ├── 0/
│   │   │   ├── file1.wav
│   │   │   ├── file2.wav
│
results/
│   ├── spectrograms_raw/
│   ├── spectrograms_lpf/
│   ├── pump_features_pipeline_raw.csv
│   ├── pump_features_pipeline_lpf.csv
```

---

## Notes

- The script handles varying sampling rates automatically.
- Full spectrogram CSV files can be very large.
- Use the selected feature CSVs for machine learning experiments.

---

## License

Specify your preferred license here (MIT / Apache 2.0 / Academic Use).

---

## Author

Nadeeka Kiringoda  
PhD Research – Audio Signal Processing / Industrial AI
