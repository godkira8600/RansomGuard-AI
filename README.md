<div align="center">

# 🛡️ RansomGuard AI

**AI-Based Ransomware Behavior Detection Using Machine Learning**

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](#-license)
[![Status](https://img.shields.io/badge/Status-In%20Development-yellow.svg)](#)
[![scikit--learn](https://img.shields.io/badge/ML-Scikit--learn-orange.svg)](https://scikit-learn.org/)

*Detecting ransomware through behavior, not destruction.*

[Overview](#-overview) •
[Features](#-features) •
[Architecture](#️-architecture) •
[Installation](#-installation) •
[Usage](#️-usage) •
[Project Structure](#-project-structure) •
[Roadmap](#️-roadmap)

</div>

---

## 📖 Overview

**RansomGuard AI** is a cybersecurity research project that applies machine learning to detect ransomware-like behavior through real-time filesystem monitoring. Rather than working with real ransomware samples, the project uses a **safe, sandboxed behavior simulator** to generate controlled file-operation patterns for training and testing purposes.

The system continuously watches file activity, logs it into a structured dataset, extracts behavioral features, and feeds them into a trained classification model that labels activity as **Normal** or **Suspicious**.

This project was built as an academic exploration of applying AI to real-world cybersecurity problems, combining machine learning, data science, and systems monitoring into a single end-to-end pipeline.

---

## 🎯 Objectives

- 🔍 Detect suspicious file activity associated with ransomware
- 📡 Collect real-time filesystem behavior
- 🗃️ Generate a safe, labeled dataset for machine learning
- 🤖 Train and evaluate an ML classification model
- 🚨 Provide real-time ransomware behavior alerts
- 🔒 Keep all testing completely isolated and safe

---

## ✨ Features

| Feature | Description |
|---|---|
| **Real-time monitoring** | Watches designated directories for file creation, modification, and rename events |
| **Safe simulation** | Generates ransomware-like activity without touching real user data |
| **Behavioral dataset** | Converts raw filesystem events into structured, labeled data |
| **ML classification** | Uses a Random Forest model to classify behavior as Normal or Suspicious |
| **Extensible pipeline** | Modular design for swapping models, features, or monitoring scope |

---

## 🏗️ Architecture

```
                 ┌─────────────────────┐
                 │   File System       │
                 │ Documents/Desktop/  │
                 │ Downloads           │
                 └──────────┬──────────┘
                            │
                            ▼
                 ┌─────────────────────┐
                 │  File Monitor       │
                 │  (Watchdog)         │
                 └──────────┬──────────┘
                            │
                            ▼
                 ┌─────────────────────┐
                 │ Behavior Logger     │
                 │      (CSV)          │
                 └──────────┬──────────┘
                            │
                            ▼
                 ┌─────────────────────┐
                 │ Data Preparation    │
                 │ & Feature Extraction│
                 └──────────┬──────────┘
                            │
                            ▼
                 ┌─────────────────────┐
                 │ Machine Learning    │
                 │      Model          │
                 └──────────┬──────────┘
                            │
                     Prediction
                            │
                  ┌─────────┴─────────┐
                  ▼                   ▼
               NORMAL             SUSPICIOUS
                                      │
                                      ▼
                                   ALERT
```

### Dataset Pipeline

```
File Activity → Behavior Logger → Raw Dataset → Data Cleaning
    → Labeling → Feature Engineering → ML Dataset
    → Model Training → Prediction
```

---

## 🧠 Machine Learning

The project uses a **supervised learning** approach. The dataset contains filesystem behavioral information such as:

- Number of file creations
- Number of modifications
- Number of renames
- File extensions involved
- Operation frequency
- Activity within a defined time window

The model learns patterns from these features and predicts whether observed behavior is **Normal** or **Suspicious**.

> **Model choice:** The initial version uses **Random Forest**, chosen for its strong performance on tabular behavioral data and its interpretability — useful both for debugging and for explaining results in an academic setting.

---

## 🧪 Safe Ransomware Simulation

RansomGuard AI **does not deploy or execute real ransomware**. A controlled simulator generates ransomware-like activity strictly inside dedicated test folders:

```
tests/
└── Documents/
```

The simulator can:

- ✅ Create test files
- ✅ Modify text files
- ✅ Rename files with a `.locked` extension

This produces realistic suspicious behavioral patterns **without** encrypting, destroying, or interacting with real user data.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| **Python** | Core development language |
| **Watchdog** | Filesystem event monitoring |
| **Pandas** | Dataset processing and manipulation |
| **NumPy** | Numerical/data operations |
| **Scikit-learn** | Model training and evaluation |
| **Matplotlib** | Data visualization |
| **Joblib** | Model serialization/storage |
| **CSV** | Dataset storage format |
| **Tkinter** | Optional desktop dashboard |

---

## 📁 Project Structure

```
RansomGuard-AI/
│
├── main.py                        # Entry point
│
├── simulator/
│   └── simulator.py                # Safe ransomware behavior simulator
│
├── dataset/
│   ├── behavior_dataset.csv        # Raw logged behavior
│   └── ml_dataset.csv              # Processed, feature-engineered dataset
│
├── ml/
│   ├── prepare_dataset.py          # Cleaning & labeling
│   ├── feature_engineering.py      # Feature extraction
│   ├── train_model.py              # Model training
│   └── evaluate_model.py           # Model evaluation
│
├── model/
│   └── ransomware_model.pkl        # Trained model artifact
│
├── tests/
│   └── Documents/                  # Sandboxed simulation directory
│
├── requirements.txt
│
└── README.md
```

---

## 🚀 Installation

### Prerequisites

- Python 3.9 or higher
- pip

### Steps

```bash
# Clone the repository
git clone https://github.com/<your-username>/RansomGuard-AI.git
cd RansomGuard-AI

# (Optional) Create a virtual environment
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

---

## ▶️ Usage

### 1. Run the file monitor

```bash
python main.py
```

This starts real-time monitoring of the configured directories and begins logging file activity.

### 2. Run the safe simulator (optional, for generating test data)

```bash
python simulator/simulator.py
```

This generates controlled, ransomware-like activity inside `tests/Documents/` only.

### 3. Prepare the dataset

```bash
python ml/prepare_dataset.py
python ml/feature_engineering.py
```

### 4. Train the model

```bash
python ml/train_model.py
```

### 5. Evaluate the model

```bash
python ml/evaluate_model.py
```

> Trained models are saved to `model/ransomware_model.pkl` and can be reloaded for real-time predictions.

---

## 🔐 Safety Notice

This project is intended strictly for **educational and defensive cybersecurity research**. The included simulator operates only within designated test directories and does **not**:

- ❌ Encrypt real files
- ❌ Delete user files
- ❌ Spread across systems
- ❌ Modify system files
- ❌ Deploy actual malware

Do not modify the simulator to target real directories or production systems.

---

## 🎓 Academic Relevance

RansomGuard AI intersects several areas of computer science:

| Domain | Contribution |
|---|---|
| **Artificial Intelligence** | Machine learning-based behavior classification |
| **Machine Learning** | Dataset preparation, feature engineering, training, and evaluation |
| **Cybersecurity** | Ransomware behavior detection methodology |
| **Data Science** | Behavioral data collection and analysis |
| **Python Development** | Real-time monitoring and system integration |

This makes the project well suited to coursework in *AI in Scientific Research and Business Applications*, demonstrating a practical application of AI to a real-world cybersecurity problem.

---

## 🗺️ Roadmap

- [ ] Real-time threat scoring
- [ ] Additional behavioral features
- [ ] Support for multiple ML algorithms
- [ ] Model comparison benchmarks
- [ ] Graphs and analytics dashboard
- [ ] Desktop GUI dashboard
- [ ] Alert notification system
- [ ] Process-level monitoring
- [ ] Automated model retraining
- [ ] Advanced anomaly detection

---

## 🤝 Contributing

This is currently an individual academic project, but suggestions and feedback are welcome. If you'd like to contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature`)
3. Commit your changes (`git commit -m 'Add some feature'`)
4. Push to the branch (`git push origin feature/your-feature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the **MIT License** — see the `LICENSE` file for details.

---

## 👨‍💻 Author

**Project Type:** Individual Project — Cybersecurity + Artificial Intelligence + Machine Learning

<div align="center">

*RansomGuard AI: Detecting ransomware through behavior, not destruction.*

</div>
