Overview

This MATLAB script processes a folder of .wav files and generates:

Spectrogram images (RAW + Low-Pass Filtered versions)

Full spectrogram CSVs (flattened dB spectrogram bins)

Feature pipeline CSVs (RMS, ZCR, spectral stats, MFCC summary stats, log-mel summary stats)

Selected-column feature CSVs (a curated subset for modeling)

It is designed for audio classification / condition monitoring workflows (e.g., pump/fan datasets), with optional low-pass filtering to reduce high-frequency noise.
