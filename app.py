+# ===============================
# IMPORT LIBRARIES
# ===============================
import streamlit as st
import pandas as pd
import numpy as np
import time
import matplotlib.pyplot as plt

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# ===============================
# LOAD DATASET
# ===============================
@st.cache_data
def load_data():
    data = pd.read_csv("Big_data_dataset.csv")
    return data

data = load_data()

# ===============================
# TITLE
# ===============================
st.title("🔐 Ransomware Attack Detection System")
st.markdown("### Detection using Processor & Disk Usage Data")

# ===============================
# SHOW DATA
# ===============================
if st.checkbox("Show Dataset"):
    st.write(data.head())

# ===============================
# FEATURES & TARGET
# ===============================
X = data.drop("status", axis=1)
y = data["status"]

# ===============================
# SPLIT DATA
# ===============================
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ===============================
# SCALING
# ===============================
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# ===============================
# MODEL TRAINING
# ===============================
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# ===============================
# SESSION STATE FOR LIVE DATA
# ===============================
if "history" not in st.session_state:
    st.session_state.history = []

# ===============================
# USER INPUT SECTION
# ===============================
st.subheader("💻 Enter System Parameters")

cpu = st.slider("CPU Utilization (%)", 0, 100, 50)
memory = st.slider("Memory Usage (%)", 0, 100, 50)
disk = st.slider("Disk I/O (%)", 0, 100, 50)
latency = st.slider("Network Latency", 0, 300, 100)
process = st.number_input("Process Count", 0, 1000, 100)
thread = st.number_input("Thread Count", 0, 2000, 200)
context = st.number_input("Context Switches", 0, 5000, 500)
cache = st.slider("Cache Miss Rate", 0.0, 1.0, 0.5)
temp = st.slider("Temperature", 0, 100, 50)
power = st.number_input("Power Consumption", 0, 500, 100)
uptime = st.number_input("Uptime", 0, 100000, 1000)

# ===============================
# PREDICTION BUTTON
# ===============================
if st.button("🔍 Predict"):

    input_data = np.array([[cpu, memory, disk, latency, process,
                            thread, context, cache, temp, power, uptime]])

    input_scaled = scaler.transform(input_data)
    prediction = model.predict(input_scaled)[0]

    # Save history
    st.session_state.history.append({
        "CPU": cpu,
        "Disk": disk,
        "Status": prediction
    })

    # ===============================
    # RESULT DISPLAY
    # ===============================
    if prediction == 1:
        st.error("🚨 ALERT: Ransomware Attack Detected!")
        st.warning("⚠️ High CPU and Disk usage detected!")

        # ===============================
        # DEFENSE SYSTEM (SIMULATION)
        # ===============================
        st.subheader("🛡️ Defense System Activated")

        with st.spinner("Scanning system processes..."):
            time.sleep(2)

        st.write("🔍 Suspicious process found: **encryptor.exe**")

        if st.button("❌ Kill Malicious Process"):
            st.success("✅ Process terminated successfully!")
            st.write("🧹 System is now secure.")

    else:
        st.success("✅ System is Normal")

# ===============================
# LIVE VISUALIZATION
# ===============================
if len(st.session_state.history) > 0:

    st.subheader("📊 Live Monitoring (CPU vs Disk)")

    hist_df = pd.DataFrame(st.session_state.history)

    fig, ax = plt.subplots()

    for status in hist_df["Status"].unique():
        subset = hist_df[hist_df["Status"] == status]

        if status == 1:
            label = "Attack"
            marker = "x"
        else:
            label = "Normal"
            marker = "o"

        ax.scatter(subset["CPU"], subset["Disk"], label=label)

    ax.set_xlabel("CPU Usage")
    ax.set_ylabel("Disk Usage")
    ax.legend()

    st.pyplot(fig)

# ===============================
# MODEL ACCURACY
# ===============================
accuracy = model.score(X_test, y_test)
st.write(f"### 🎯 Model Accuracy: {accuracy:.2f}")