import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
import os
import sys

# 1. Load data (replace path if necessary)
DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(DIR)

root_path = f"{DIR}/pump-data/0db/ID_00/0"

# Create a dictionary {number: filename}, filtering by extension (split by the last dot)
csv_files = {
    i: f
    for i, f in enumerate(
        (x for x in os.listdir(root_path) if x.rsplit(".", 1)[-1] == "csv"), 1
    )
}

# Print available options
for i, f in csv_files.items():
    print(f"[{i}] {f}")

# Get user choice, extract name from dictionary, and join with root path
selected_number = int(input("Select a number: "))
file_path = os.path.join(root_path, csv_files[selected_number])

df = pd.read_csv(file_path)

# Set plot style
sns.set_theme(style="whitegrid")

# ---------------------------------------------------------
# PLOT 1: Class balance
# ---------------------------------------------------------
plt.figure(figsize=(6, 4))
sns.countplot(data=df, x="label", palette="Set2")
plt.title("Class Distribution in Dataset (Balance)")
plt.xlabel("Label")
plt.ylabel("Number of Samples")
plt.show()

# ---------------------------------------------------------
# PLOT 2: Distribution of key features (Boxplots)
# ---------------------------------------------------------
# Select a few representative features to show
features_to_plot = ["rms_mean", "zcr_mean", "centroid_mean", "rolloff_mean"]

fig, axes = plt.subplots(2, 2, figsize=(12, 10))
for i, feature in enumerate(features_to_plot):
    row, col = divmod(i, 2)
    sns.boxplot(data=df, x="label", y=feature, ax=axes[row, col], palette="Set2")
    axes[row, col].set_title(f"Feature Distribution: {feature}")
plt.tight_layout()
plt.show()

# ---------------------------------------------------------
# PLOT 3: Correlation Matrix (For basic features)
# ---------------------------------------------------------
# Plotting correlation for all >150 features would be unreadable.
# We select only basic time and frequency domain features.
basic_features = [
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

corr_matrix = df[basic_features].corr()

plt.figure(figsize=(10, 8))
sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", fmt=".2f", vmin=-1, vmax=1)
plt.title("Correlation Matrix for Basic Features")
plt.show()

# ---------------------------------------------------------
# PLOT 4: PCA Projection (Visualization of class separation)
# ---------------------------------------------------------
# Extract only numeric columns for dimensionality reduction
# FIX: Drop 'label', 'filename', and ensure only numeric data is kept
X = df.drop(columns=["label", "filename"], errors="ignore")

# Optionally remove 'duration' if it is constant for all files
if "duration" in X.columns:
    X = X.drop(columns=["duration"])

# Final safety net: keep only numeric columns
X_numeric = X.select_dtypes(include=["number"])
y = df["label"]

# Projection algorithms require standardized data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X_numeric)

# Reduction to 2 dimensions
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

# Create a new DataFrame for visualization
df_pca = pd.DataFrame(data=X_pca, columns=["PC1", "PC2"])
df_pca["label"] = y

plt.figure(figsize=(8, 6))
sns.scatterplot(data=df_pca, x="PC1", y="PC2", hue="label", palette="Set1", alpha=0.7)
plt.title("Dataset Visualization in PCA Space (2D)")
plt.xlabel("Principal Component 1 (PC1)")
plt.ylabel("Principal Component 2 (PC2)")
plt.show()
