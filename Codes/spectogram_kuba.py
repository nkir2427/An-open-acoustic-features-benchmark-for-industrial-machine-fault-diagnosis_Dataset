import os
import sys
import glob
import re
import numpy as np
import pandas as pd
import librosa
import librosa.display
import scipy.signal
import matplotlib.pyplot as plt

# ================= CONFIG =================
DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(DIR)

root_folder = f"{DIR}/pump-data/0db/ID_00/0"
out_root = f"{DIR}/results/pump-data/0db/ID_00/0"  # output folder

# Automatically extract the label (e.g., 'pump', 'fan') from the folder name
label = os.path.basename(os.path.normpath(root_folder)).lower()
# We will use 'dataset_name' to name the CSV files, this can be hardcoded, e.g., dataset_name = "pump"
dataset_name = label if label else "dataset"

img_raw_folder = os.path.join(out_root, "spectrograms_raw")
img_lpf_folder = os.path.join(out_root, "spectrograms_lpf")

os.makedirs(out_root, exist_ok=True)
os.makedirs(img_raw_folder, exist_ok=True)
os.makedirs(img_lpf_folder, exist_ok=True)

# Retrieve wav files (case-insensitive)
file_list = glob.glob(os.path.join(root_folder, "*.[wW][aA][vV]"))
n_files = len(file_list)

if n_files == 0:
    raise FileNotFoundError(f"No WAV files found in: {root_folder}")

print(f"Found {n_files} wav files")

# ================= PARAMETERS =================
num_mfcc = 13
num_mel_bands = 64

frame_length = 1024
frame_overlap = 512
hop_length = frame_length - frame_overlap  # 512
n_fft = 1024
num_mel_filters = 26
pre_emph_coef = 0.97

eps = np.finfo(float).eps

# ================= INIT FILTERS =================
# Load the first file to obtain fs
_, fs = librosa.load(file_list[0], sr=None, mono=True)

# Design an LPF IIR filter (Chebyshev Type I, similar to default 'lowpassiir' in MATLAB)
# Order 8, ripple 0.2 dB, f_cutoff = 4000 Hz
sos_lpf = scipy.signal.cheby1(
    N=8, rp=0.2, Wn=4000, btype="lowpass", fs=fs, output="sos"
)

# ================= PREALLOC & HEADERS =================
# Precalculate spectrogram to find n_bins
dummy_x = np.zeros(n_fft)
dummy_S = librosa.stft(dummy_x, n_fft=n_fft, hop_length=hop_length, window="hamming")
n_bins = dummy_S.shape[0] * dummy_S.shape[1]  # For the full vector of bins

# Data lists (in Python, lists of dicts or lists of lists are faster than preallocating large zero matrices)
spectro_matrix_raw = []
spectro_matrix_lpf = []
features_raw = []
features_lpf = []

# ================= MAIN LOOP =================
for k, filepath in enumerate(file_list, start=1):
    wav_name = os.path.basename(filepath)
    print(f"Processing {k}/{n_files} : {wav_name}")

    # Create base_name for files
    base_name = re.sub(r'[<>:"/\\|?*]', "_", wav_name[:-4])
    if not base_name:
        base_name = f"file_{k:04d}"

    # Load audio (librosa automatically converts to mono (mean) and normalizes)
    x, fs_local = librosa.load(filepath, sr=None, mono=True)
    duration = len(x) / fs_local

    # Update the filter if fs changed (though this rarely happens in a single dataset)
    if fs_local != fs:
        fs = fs_local
        sos_lpf = scipy.signal.cheby1(
            N=8, rp=0.2, Wn=4000, btype="lowpass", fs=fs, output="sos"
        )

    # Apply the filter (using sosfilt, which corresponds to MATLAB's filter() function, without phase shift)
    x_lpf = scipy.signal.sosfilt(sos_lpf, x)

    # ===== Spectrograms =====
    # raw
    S_raw_cplx = librosa.stft(x, n_fft=n_fft, hop_length=hop_length, window="hamming")
    mag = np.abs(S_raw_cplx)
    S_dB_raw = 10 * np.log10(mag**2 + eps)

    # lpf
    S_lpf_cplx = librosa.stft(
        x_lpf, n_fft=n_fft, hop_length=hop_length, window="hamming"
    )
    mag_lpf = np.abs(S_lpf_cplx)
    S_dB_lpf = 10 * np.log10(mag_lpf**2 + eps)

    # ===== Save images (RAW + LPF) =====
    out_raw_img = os.path.join(img_raw_folder, f"{k:04d}_{base_name}_spec_raw.png")
    out_lpf_img = os.path.join(img_lpf_folder, f"{k:04d}_{base_name}_spec_lpf.png")

    # Use Matplotlib for saving, 'viridis' is the Python equivalent of 'parula' in MATLAB
    fig, ax = plt.subplots()
    img = librosa.display.specshow(
        S_dB_raw,
        y_axis="linear",
        x_axis="time",
        sr=fs,
        hop_length=hop_length,
        cmap="viridis",
        ax=ax,
    )
    ax.set_title(f"Spectrogram RAW | {wav_name}")
    fig.colorbar(img, ax=ax, format="%+2.f dB")
    fig.savefig(out_raw_img, dpi=120, bbox_inches="tight")
    plt.close(fig)

    fig, ax = plt.subplots()
    img = librosa.display.specshow(
        S_dB_lpf,
        y_axis="linear",
        x_axis="time",
        sr=fs,
        hop_length=hop_length,
        cmap="viridis",
        ax=ax,
    )
    ax.set_title(f"Spectrogram LPF | {wav_name}")
    fig.colorbar(img, ax=ax, format="%+2.f dB")
    fig.savefig(out_lpf_img, dpi=120, bbox_inches="tight")
    plt.close(fig)

    # ===== Feature extraction =====
    # center=False aligns framing more closely with the behavior of MATLAB's "buffer(..., 'nodelay')"
    rmsF = librosa.feature.rms(
        y=x, frame_length=frame_length, hop_length=hop_length, center=False
    )[0]
    rmsF_lpf = librosa.feature.rms(
        y=x_lpf, frame_length=frame_length, hop_length=hop_length, center=False
    )[0]

    zcrF = librosa.feature.zero_crossing_rate(
        y=x, frame_length=frame_length, hop_length=hop_length, center=False
    )[0]
    zcrF_lpf = librosa.feature.zero_crossing_rate(
        y=x_lpf, frame_length=frame_length, hop_length=hop_length, center=False
    )[0]

    sc = librosa.feature.spectral_centroid(S=mag, sr=fs)[0]
    sc_lpf = librosa.feature.spectral_centroid(S=mag_lpf, sr=fs)[0]

    sb = librosa.feature.spectral_bandwidth(S=mag, sr=fs)[0]
    sb_lpf = librosa.feature.spectral_bandwidth(S=mag_lpf, sr=fs)[0]

    sr = librosa.feature.spectral_rolloff(S=mag, sr=fs, roll_percent=0.85)[0]
    sr_lpf = librosa.feature.spectral_rolloff(S=mag_lpf, sr=fs, roll_percent=0.85)[0]

    # Pre-emphasis + MFCC
    x_pre = librosa.effects.preemphasis(x, coef=pre_emph_coef)
    x_lpf_pre = librosa.effects.preemphasis(x_lpf, coef=pre_emph_coef)

    coeffs = librosa.feature.mfcc(
        y=x_pre,
        sr=fs,
        n_mfcc=num_mfcc,
        n_fft=n_fft,
        hop_length=hop_length,
        n_mels=num_mel_filters,
        window="hamming",
        center=False,
    )
    coeffs_lpf = librosa.feature.mfcc(
        y=x_lpf_pre,
        sr=fs,
        n_mfcc=num_mfcc,
        n_fft=n_fft,
        hop_length=hop_length,
        n_mels=num_mel_filters,
        window="hamming",
        center=False,
    )

    # Vectorized means and variances. (ddof=1 is key to matching MATLAB results)
    mfcc_mu = np.mean(coeffs, axis=1)
    mfcc_var = np.var(coeffs, axis=1, ddof=1)
    mfcc_mu_lpf = np.mean(coeffs_lpf, axis=1)
    mfcc_var_lpf = np.var(coeffs_lpf, axis=1, ddof=1)

    # Log-Mel Spectrogram (Hann window)
    mel = librosa.feature.melspectrogram(
        y=x,
        sr=fs,
        n_fft=n_fft,
        hop_length=hop_length,
        n_mels=num_mel_bands,
        window="hann",
        center=False,
    )
    mel_lpf = librosa.feature.melspectrogram(
        y=x_lpf,
        sr=fs,
        n_fft=n_fft,
        hop_length=hop_length,
        n_mels=num_mel_bands,
        window="hann",
        center=False,
    )

    logmel = np.log10(mel + eps)
    logmel_lpf = np.log10(mel_lpf + eps)

    logmel_mu = np.mean(logmel, axis=1)
    logmel_std = np.std(logmel, axis=1, ddof=1)
    logmel_mu_lpf = np.mean(logmel_lpf, axis=1)
    logmel_std_lpf = np.std(logmel_lpf, axis=1, ddof=1)

    # ===== Store FULL spectrogram CSV rows =====
    # Flattening the matrix 'F' (Fortran) simulates the behavior of MATLAB's (:) operator
    spec_flat_raw = S_dB_raw.flatten("F")
    spec_flat_lpf = S_dB_lpf.flatten("F")

    spectro_matrix_raw.append(
        [
            wav_name,
            duration,
            np.mean(rmsF),
            np.mean(sc),
            np.mean(sb),
            np.mean(sr),
            np.mean(zcrF),
            label,
        ]
        + spec_flat_raw.tolist()
    )
    spectro_matrix_lpf.append(
        [
            wav_name,
            duration,
            np.mean(rmsF_lpf),
            np.mean(sc_lpf),
            np.mean(sb_lpf),
            np.mean(sr_lpf),
            np.mean(zcrF_lpf),
            label,
        ]
        + spec_flat_lpf.tolist()
    )

    # ===== Store pipeline features =====
    features_raw.append(
        [
            wav_name,
            duration,
            label,
            np.mean(rmsF),
            np.std(rmsF, ddof=1),
            np.mean(zcrF),
            np.std(zcrF, ddof=1),
            np.mean(sc),
            np.std(sc, ddof=1),
            np.mean(sb),
            np.std(sb, ddof=1),
            np.mean(sr),
            np.std(sr, ddof=1),
            *mfcc_mu,
            *mfcc_var,
            *logmel_mu,
            *logmel_std,
        ]
    )

    features_lpf.append(
        [
            wav_name,
            duration,
            label,
            np.mean(rmsF_lpf),
            np.std(rmsF_lpf, ddof=1),
            np.mean(zcrF_lpf),
            np.std(zcrF_lpf, ddof=1),
            np.mean(sc_lpf),
            np.std(sc_lpf, ddof=1),
            np.mean(sb_lpf),
            np.std(sb_lpf, ddof=1),
            np.mean(sr_lpf),
            np.std(sr_lpf, ddof=1),
            *mfcc_mu_lpf,
            *mfcc_var_lpf,
            *logmel_mu_lpf,
            *logmel_std_lpf,
        ]
    )

# ================= WRITE CSV FILES =================
print("Saving CSV files...")

# FULL spectrogram CSV headers
n_bins_actual = len(spectro_matrix_raw[0]) - 8
bin_headers = [f"bin{i}" for i in range(1, n_bins_actual + 1)]
spec_headers = [
    "filename",
    "duration",
    "rms",
    "spectral_centroid",
    "spectral_bandwidth",
    "rolloff",
    "zero_crossing_rate",
    "label",
] + bin_headers

df_spec_raw = pd.DataFrame(spectro_matrix_raw, columns=spec_headers)
df_spec_lpf = pd.DataFrame(spectro_matrix_lpf, columns=spec_headers)

df_spec_raw.to_csv(
    os.path.join(out_root, f"{dataset_name}_spectrogram_raw_full.csv"), index=False
)
df_spec_lpf.to_csv(
    os.path.join(out_root, f"{dataset_name}_spectrogram_lpf_full.csv"), index=False
)

# Pipeline feature tables headers
mfcc_cols = [f"mfcc_mu_{i}" for i in range(1, num_mfcc + 1)] + [
    f"mfcc_var_{i}" for i in range(1, num_mfcc + 1)
]
mel_cols = [f"logmel_mu_band_{i}" for i in range(1, num_mel_bands + 1)] + [
    f"logmel_std_band_{i}" for i in range(1, num_mel_bands + 1)
]
pipeline_headers = (
    [
        "filename",
        "duration",
        "label",
        "rms_mean",
        "rms_std",
        "zcr_mean",
        "zcr_std",
        "centroid_mean",
        "centroid_std",
        "bandwidth_mean",
        "bandwidth_std",
        "rolloff_mean",
        "rolloff_std",
    ]
    + mfcc_cols
    + mel_cols
)

df_feat_raw = pd.DataFrame(features_raw, columns=pipeline_headers)
df_feat_lpf = pd.DataFrame(features_lpf, columns=pipeline_headers)

df_feat_raw.to_csv(
    os.path.join(out_root, f"{dataset_name}_features_pipeline_raw.csv"), index=False
)
df_feat_lpf.to_csv(
    os.path.join(out_root, f"{dataset_name}_features_pipeline_lpf.csv"), index=False
)

# ================= NEW: WRITE SELECTED COLUMN CSVs =================
cols_selected = [
    "filename",
    "duration",
    "label",
    "rms_mean",
    "rms_std",
    "zcr_mean",
    "zcr_std",
    "centroid_mean",
    "centroid_std",
    "bandwidth_mean",
    "bandwidth_std",
    "rolloff_mean",
    "rolloff_std",
]
cols_selected += [f"mfcc_mu_{i}" for i in range(1, 14)]
cols_selected += [f"mfcc_var_{i}" for i in range(1, 14)]
cols_selected += [f"logmel_mu_band_{i}" for i in range(1, 65)]
cols_selected += [f"logmel_std_band_{i}" for i in range(1, 65)]

# Validate if the selected columns exist in the dataframe
missing_raw = set(cols_selected) - set(df_feat_raw.columns)
if missing_raw:
    raise ValueError(f"RAW pipeline table missing columns: {', '.join(missing_raw)}")

df_feat_raw[cols_selected].to_csv(
    os.path.join(out_root, f"{dataset_name}_features_pipeline_raw_selected.csv"),
    index=False,
)
df_feat_lpf[cols_selected].to_csv(
    os.path.join(out_root, f"{dataset_name}_features_pipeline_lpf_selected.csv"),
    index=False,
)

print("✅ ALL FILES GENERATED SUCCESSFULLY")
