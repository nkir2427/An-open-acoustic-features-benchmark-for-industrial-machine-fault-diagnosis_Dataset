# 
# 🔊 Data Analysis using MIMII Feature based Dataset

Under this section is based on https://scikit-learn.org/stable/auto_examples/ensemble/plot_forest_importances.html,  this document and done the analysis of the raw datasets to understand how it gained the results 

---

## 📁 Project Structure

```
project/
│── data_Analytics/                     # Dataset folder (user-defined)
│   └── codes
│       └──data_analytics_mimii_data_-6db.ipynb
│       └──data_analytics_mimii_data_0db.ipynb
│       └──data_analytics_mimii_data_6db.ipynb
│   └── datasets
│       └── Fan
│       └── Pump
│       └── slider
│       └──valve
│   └── Images   # Outputs (plots, models)
│   └──  README.md
```

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```bash
git clone <your-repo-link>
cd project
```

---

## 📊 Dataset Configuration

### 🔁 Change Dataset Location

Inside the notebook, update the dataset paths according to the reqirement:
example : 
```python
df_6db_id_00 = pd.read_csv('C:/Users/User/Documents/experiment_2/Data_set/6_db_fan/id_00_raw.csv')
```


### 🔄 Change Dataset Type (Important)

The MIMII dataset contains different noise levels:

| Dataset Type | Description             |
| ------------ | ----------------------- |
| `0dB`        | Clean signal (no noise) |
| `6dB`        | Moderate noise          |
| `-6dB`       | High noise              |

There are three notebooks to cover each dataset Type :

data_analytics_mimii_data_-6db.ipynb
data_analytics_mimii_data_0db.ipynb
data_analytics_mimii_data_6db.ipynb

---


## 🚀 Running the Notebook

Open the notebook:

```bash
jupyter notebook
```

Run:

```
data_analytics_mimii_data_0db.ipynb
```

---

## 🌳 Feature Importance

This project uses:

* Random Forest for feature importance
* Permutation importance for robustness

Example:

```python
from sklearn.inspection import permutation_importance

result = permutation_importance(model, X_test, y_test)
```

---

## 📉 Output

* Feature importance plots
* Selected top features
* Model evaluation metrics

---

## ⚠️ Common Issues

### ❌ GitHub not showing plots

✔️ Solution:

* Run all cells
* Save notebook after `plt.show()`

---

### ❌ Path errors

✔️ Always use:

* Relative paths OR
* Correct absolute paths

---

### ❌ No important features found

✔️ Adjust threshold:

```python
threshold = 0.0001
```

---

## 🧠 Future Improvements

* SHAP-based explainability
* Deep learning models (CNN, LSTM)
* Multimodal anomaly detection

---

## 👤 Author

Nadeeka Kiringoda 
PhD Researcher 

---

## ⭐ Contribution

Feel free to fork, improve, and submit pull requests!

---
