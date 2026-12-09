# 🔐 Detection of Ransomware Attacks Using Processor and Disk Usage Data

A machine learning project that detects ransomware activity from system performance data such as CPU utilization, disk I/O, memory usage, and other system metrics. It includes a Streamlit web app where you enter system parameters and get an instant prediction of whether the system is **Normal** or under a **Ransomware Attack**.

## Features

- Random Forest classifier trained on system usage data
- Feature scaling with `StandardScaler`
- Interactive Streamlit interface with sliders and number inputs
- Instant prediction: Normal vs. Ransomware Attack
- Live scatter plot of CPU vs. Disk usage for past predictions
- Simulated defense workflow when an attack is detected
- Model accuracy displayed in the app

## Project Structure

| File | Description |
|---|---|
| `app.py` | Streamlit web app (loads data, trains the model, and makes predictions) |
| `training.ipynb` | Jupyter notebook for data exploration and model training |
| `Big_data_dataset.csv` | Dataset of system usage metrics with a `status` label |
| `model.pkl` | Saved trained model (from the notebook) |
| `scaler.pkl` | Saved `StandardScaler` (from the notebook) |
| `requirements.txt` | Python dependencies |

## Input Features

The model takes 11 system metrics:

1. CPU Utilization (%)
2. Memory Usage (%)
3. Disk I/O (%)
4. Network Latency
5. Process Count
6. Thread Count
7. Context Switches
8. Cache Miss Rate
9. Temperature
10. Power Consumption
11. Uptime

The target column is `status`:
- `0` = Normal
- `1` = Ransomware attack

## Technologies Used

- Python
- Streamlit
- scikit-learn (Random Forest, StandardScaler)
- pandas, NumPy
- Matplotlib

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Jkinnera-1/ransomware-detection-cpu-disk-usage.git
cd ransomware-detection-cpu-disk-usage
```

2. (Optional) Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

3. Install the dependencies:

```bash
pip install -r requirements.txt
```

## Running the App

```bash
streamlit run app.py
```

The app opens in your browser at `http://localhost:8501`.

## How It Works

1. The dataset is loaded from `Big_data_dataset.csv`.
2. The data is split into 80% training and 20% testing sets.
3. Features are standardized using `StandardScaler`.
4. A Random Forest classifier (100 trees) is trained on the training set.
5. The user enters system parameters in the app.
6. The input is scaled and passed to the model, which predicts Normal or Attack.
7. Prediction history is plotted as a CPU vs. Disk usage scatter chart.

## Note

The "Defense System" shown after an attack is detected is a **simulation** for demonstration purposes. It does not scan or terminate real processes.

## Author

**Kinnera**
GitHub: [Jkinnera-1](https://github.com/Jkinnera-1)
