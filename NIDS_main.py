# =========================
# AI-Based Network Intrusion Detection System
# =========================

import streamlit as st
import pandas as pd
import numpy as np
import datetime

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix

import seaborn as sns
import matplotlib.pyplot as plt

# -------------------------
# PAGE CONFIG
# -------------------------
st.set_page_config(
    page_title="AI NIDS Dashboard",
    layout="wide"
)

# -------------------------
# TITLE
# -------------------------
st.title("AI-Based Network Intrusion Detection System")
st.write(
    "This project uses Machine Learning (Random Forest) to detect "
    "whether network traffic is **Normal** or **Malicious** and also "
    "determines the **Risk Level**."
)

st.divider()

# -------------------------
# SESSION STATE
# -------------------------
if "history" not in st.session_state:
    st.session_state.history = []

# -------------------------
# DATA GENERATION
# -------------------------
@st.cache_data
def load_data():
    np.random.seed(42)
    samples = 3000

    data = {
        "Destination_Port": np.random.randint(1, 65535, samples),
        "Flow_Duration": np.random.randint(1, 100000, samples),
        "Total_Fwd_Packets": np.random.randint(1, 100, samples),
        "Packet_Length_Mean": np.random.uniform(40, 1500, samples),
        "Active_Mean": np.random.uniform(1, 1000, samples),
        "Label": np.random.choice([0, 1], size=samples, p=[0.7, 0.3])
    }

    df = pd.DataFrame(data)

    df.loc[df["Label"] == 1, "Total_Fwd_Packets"] += np.random.randint(
        50, 200, size=len(df[df["Label"] == 1])
    )
    df.loc[df["Label"] == 1, "Flow_Duration"] = np.random.randint(
        1, 1000, size=len(df[df["Label"] == 1])
    )

    return df

df = load_data()

# -------------------------
# SIDEBAR
# -------------------------
st.sidebar.header("Model Settings")

train_percent = st.sidebar.slider("Training Data (%)", 60, 90, 80)
n_trees = st.sidebar.slider("Number of Trees", 50, 200, 100)

# -------------------------
# DATA SPLIT
# -------------------------
X = df.drop("Label", axis=1)
y = df["Label"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=(100 - train_percent) / 100,
    random_state=42
)

# -------------------------
# MODEL TRAINING
# -------------------------
st.subheader("1️⃣ Train Machine Learning Model")

if st.button("Train Model"):
    with st.spinner("Training model..."):
        model = RandomForestClassifier(
            n_estimators=n_trees,
            random_state=42
        )
        model.fit(X_train, y_train)
        st.session_state["model"] = model
    st.success("✅ Model trained successfully!")

# -------------------------
# MODEL PERFORMANCE
# -------------------------
st.subheader("2️⃣ Model Performance")

if "model" in st.session_state:
    model = st.session_state["model"]
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)

    col1, col2 = st.columns(2)
    col1.metric("Accuracy", f"{acc * 100:.2f}%")
    col2.metric("Total Records", len(df))

    cm = confusion_matrix(y_test, y_pred)
    fig, ax = plt.subplots(figsize=(4, 4))
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", ax=ax)
    st.pyplot(fig)
else:
    st.warning("Please train the model first.")

# -------------------------
# LIVE TRAFFIC
# -------------------------
st.subheader("3️⃣ Live Traffic Simulator")

c1, c2, c3, c4 = st.columns(4)

flow_duration = c1.number_input("Flow Duration", 0, 100000, 500)
total_packets = c2.number_input("Total Packets", 0, 500, 50)
packet_len = c3.number_input("Packet Length Mean", 0, 1500, 400)
active_mean = c4.number_input("Active Mean", 0, 1000, 100)

if st.button("Analyze Traffic"):
    if "model" in st.session_state:
        input_data = np.array([[80, flow_duration, total_packets, packet_len, active_mean]])
        model = st.session_state["model"]

        prediction = model.predict(input_data)[0]
        probability = model.predict_proba(input_data)[0][1]

        if probability < 0.5:
            risk = "Low Risk"
        elif probability < 0.8:
            risk = "Medium Risk"
        else:
            risk = "High Risk"

        if prediction == 1:
            st.error(f"🚨 Attack Detected ({risk})")
        else:
            st.success("✅ Normal Traffic")

        st.session_state.history.append({
            "Time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "Prediction": "Attack" if prediction else "Normal",
            "Risk Level": risk,
            "Probability": round(probability, 2)
        })
    else:
        st.error("Train the model first!")

# -------------------------
# HISTORY
# -------------------------
st.subheader("4️⃣ Traffic Analysis History")

if st.session_state.history:
    st.dataframe(pd.DataFrame(st.session_state.history))
else:
    st.info("No traffic analyzed yet.")
