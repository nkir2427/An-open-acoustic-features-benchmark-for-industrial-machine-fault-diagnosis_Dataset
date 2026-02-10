# MIMII Feature Datasets

## Overview
This repository contains a numerical feature dataset derived from the **MIMII Fan audio dataset**. The original `.wav` waveform files were processed to extract numerical features for use in machine learning–based anomaly detection experiments.

The dataset was generated as part of an academic research study and is intended to support reproducibility and further research in audio-based anomaly detection.

---

## Dataset Description
- **Source dataset:** MIMII  Sound Datasets  (https://zenodo.org/records/3384388)
- **Original data format:** `.wav` audio files  
- **Derived data format:** Numerical feature representations  
- **Feature extraction:** MATLAB-based signal processing and feature extraction scripts  
- **Use case:** Machine learning and anomaly detection research  

The extracted features were used in experimental evaluations reported in an academic publication.

---

## Folder Structure
```text
MIMII-Features-spectrogram-Datasets/
│
├── fan/
│       ├── -6db/ # Extracted numerical feature datasets under SNR -6dB
│       ├── 0db/ # Extracted numerical feature datasets under SNR 0dB
│       ├── 6db/  # Extracted numerical feature datasets under SNR 6dB
├── pump/
│       ├── -6db/ # Extracted numerical feature datasets under SNR -6dB
│       ├── 0db/ # Extracted numerical feature datasets under SNR 0dB
│       ├── 6db/  # Extracted numerical feature datasets under SNR 6dB
├── slide/
│       ├── -6db/ # Extracted numerical feature datasets under SNR -6dB
│       ├── 0db/ # Extracted numerical feature datasets under SNR 0dB
│       ├── 6db/  # Extracted numerical feature datasets under SNR 6dB
├── valve/
│       ├── -6db/ # Extracted numerical feature datasets under SNR -6dB
│       ├── 0db/ # Extracted numerical feature datasets under SNR 0dB
│       ├── 6db/  # Extracted numerical feature datasets under SNR 6dB
├── code/
│   ├── matlab code # MATLAB scripts used for feature extraction
└── README.md
