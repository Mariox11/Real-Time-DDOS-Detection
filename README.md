# 🛡️ Real-Time DDoS Detection with Wazuh & Machine Learning

> Revolutionizing DDoS detection by combining Cyber Intelligence with advanced Machine Learning techniques.

[![Wazuh](https://img.shields.io/badge/Wazuh-SIEM-blue)](https://wazuh.com/)
[![Docker](https://img.shields.io/badge/Docker-Container-2496ED)](https://www.docker.com/)
[![ML](https://img.shields.io/badge/ML-Random%20Forest%20%7C%20XGBoost-orange)](https://scikit-learn.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Visualization-FF4B4B)](https://streamlit.io/)

---

## 📋 Table of Contents

- [Project Overview](#-project-overview)
- [Key Features](#-key-features)
- [Architecture](#-architecture)
- [Technical Stack](#-technical-stack)
- [Installation](#-installation)
- [Usage](#-usage)
- [ML Pipeline](#-ml-pipeline)
- [Project Structure](#-project-structure)
- [Team](#-team)
- [License](#-license)

---

## 🎯 Project Overview

Modern DDoS attacks are becoming increasingly sophisticated, and traditional signature-based detection methods are no longer sufficient. This project presents a **real-time DDoS detection and response solution** that leverages the power of **Wazuh SIEM** and **Machine Learning** to predict and mitigate threats before they saturate your infrastructure.

### The Challenge

DDoS attacks evolve constantly, making static detection rules ineffective. Our solution learns from network behavior patterns to predict threats proactively.

### The Solution

We built an intelligent system that:
- 📊 Collects and decodes network flows using Wazuh
- 🤖 Analyzes patterns using advanced ML algorithms
- ⚡ Predicts attacks in real-time with **95% accuracy**
- 🔄 Creates a feedback loop to enrich Wazuh alerts with risk scores
- 📈 Provides explainable AI insights through an intuitive dashboard

---

## ✨ Key Features

- **Real-Time Detection**: Continuous monitoring and instant threat prediction
- **High Accuracy**: 95% detection rate on previously unseen data
- **Intelligent Learning**: Adaptive ML models (Random Forest & XGBoost)
- **Data Balance Handling**: Advanced SMOTE & Undersampling techniques
- **Explainable AI**: XAI visualization for analyst transparency
- **Seamless Integration**: Automated feedback loop with Wazuh SOC
- **Interactive Dashboard**: Streamlit-based interface for real-time monitoring

---

## 🏗️ Architecture

```
┌─────────────────┐
│ Network Traffic │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Wazuh SIEM     │ ◄──┐
│  (Docker)       │    │
└────────┬────────┘    │
         │             │
         ▼             │
┌─────────────────┐    │
│ Data Processing │    │ Enriched
│ & Feature Eng.  │    │ Alerts
└────────┬────────┘    │
         │             │
         ▼             │
┌─────────────────┐    │
│   ML Engine     │    │
│ RF + XGBoost    │────┘
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Streamlit UI    │
│ (Visualization) │
└─────────────────┘
```

---

## 🔧 Technical Stack

### Infrastructure
- **SIEM**: Wazuh single-node deployment
- **Containerization**: Docker & Docker Compose
- **OS**: Linux-based deployment

### Data Science & ML
- **Languages**: Python 3.x
- **ML Frameworks**: Scikit-learn, XGBoost
- **Data Processing**: Pandas, NumPy
- **Analysis**: PCA, Correlation Analysis
- **Balancing**: SMOTE, Undersampling
- **Validation**: Cross-Validation techniques

### Visualization & Interface
- **Dashboard**: Streamlit
- **Explainability**: XAI (Explainable AI) techniques

---

## 🚀 Installation

### Prerequisites

- Docker & Docker Compose installed
- Linux host (or WSL2 on Windows)
- Python 3.8+
- Minimum 4GB RAM
- 20GB free disk space

### Step 1: System Configuration

Increase max_map_count on your host (Linux). This command must be run with root permissions:

```bash
sudo sysctl -w vm.max_map_count=262144
```

To make this setting permanent:

```bash
echo "vm.max_map_count=262144" | sudo tee -a /etc/sysctl.conf
```

### Step 2: Generate SSL Certificates

Run the certificate creation script:

```bash
docker compose -f generate-indexer-certs.yml run --rm generator
```

### Step 3: Deploy Wazuh Stack

Start the environment with Docker Compose:

**Foreground mode** (see logs in real-time):
```bash
docker compose up
```

**Background mode** (detached):
```bash
docker compose up -d
```

> ⏱️ The environment takes about 1-2 minutes to fully initialize on first startup as Wazuh Indexer generates indexes and patterns.

### Step 4: Verify Deployment

Check that all containers are running:

```bash
docker compose ps
```

Access the Wazuh dashboard at: `https://localhost:443`

**Default credentials**:
- Username: `admin`
- Password: `SecretPassword` (change this in production!)

### Step 5: Install Python Dependencies

```bash
pip install -r requirements.txt
```

---

## 📖 Usage

### Starting the ML Detection Engine

1. **Run the main application**:
   ```bash
   python src/app.py
   ```

2. **Launch the real-time streamer**:
   ```bash
   python src/streamer.py
   ```

3. **Start the Streamlit dashboard**:
   ```bash
   streamlit run src/test_streamlit.csv
   ```

### Running the Complete Pipeline

Execute the automated script:
```bash
python src/FINAL_SCRIPT_AUTO.py
```

This script will:
- ✅ Connect to Wazuh and fetch network data
- ✅ Preprocess and enrich features
- ✅ Run ML predictions
- ✅ Send enriched alerts back to Wazuh
- ✅ Update the dashboard in real-time

---

## 🤖 ML Pipeline

### 1. Data Collection
Network flows are captured and decoded by Wazuh agents, then forwarded to the indexer.

### 2. Data Preprocessing
- **Exploratory Analysis**: PCA, correlation matrices
- **Feature Engineering**: Extract relevant network features
- **Data Balancing**: Handle massive class imbalance using hybrid SMOTE + Undersampling

### 3. Model Training
- **Algorithms**: Random Forest & XGBoost
- **Validation**: Cross-validation for robust performance
- **Accuracy**: 95% on real-world test data

Training notebooks are available in:
- [Random Forest Training](src/ML_training/training_notebooks/RandomForest.ipynb)
- [XGBoost Training](src/ML_training/training_notebooks/XGBoost.ipynb)

### 4. Real-Time Prediction
The trained model processes incoming traffic and assigns risk scores:
- 🟢 **Low Risk** (0.0 - 0.3): Normal traffic
- 🟡 **Medium Risk** (0.3 - 0.7): Suspicious activity
- 🔴 **High Risk** (0.7 - 1.0): DDoS attack detected

### 5. Feedback Loop
Predictions are enriched with risk scores and sent back to Wazuh for SOC integration and automated response.

---

## 📁 Project Structure

```
single-node/
├── docker-compose.yml              # Main Wazuh deployment
├── generate-indexer-certs.yml      # Certificate generation
├── README.md                        # This file
│
├── config/                          # Wazuh configuration files
│   ├── certs.yml
│   ├── wazuh_cluster/
│   ├── wazuh_dashboard/
│   ├── wazuh_indexer/
│   └── wazuh_indexer_ssl_certs/
│
└── src/                             # Application source code
    ├── app.py                       # Main application
    ├── FINAL_SCRIPT_AUTO.py         # Automated pipeline
    ├── ml_enricher.py               # ML prediction enricher
    ├── streamer.py                  # Real-time data streamer
    │
    ├── data_selection/              # Feature selection
    │   ├── selection.py
    │   └── ddos_features.csv
    │
    └── ML_training/                 # Machine learning training
        ├── data/                    # Training datasets
        ├── data_preprocessing/      # Data preprocessing notebooks
        └── model_tr/                # Model training & testing
            ├── models/              # Saved trained models
            └── training_notebooks/  # Jupyter notebooks
```

---

## 👥 Team

This project was developed by a dedicated team of cybersecurity and data science enthusiasts:

**Development Team**:
- **Noussair Fennani** - ML Engineer & Data Scientist
- **Safaa Khalladi** - Security Engineer & Developer

**Academic Advisors**:
- **Prof. AZMI Mohamed** - Project Supervisor
- **Prof. Mouaad MOHY-EDDINE** - Technical Advisor

---

## 🔐 Security Considerations

- Change default Wazuh credentials immediately in production
- Use strong passwords for all services
- Implement network segmentation
- Regularly update Docker images and dependencies
- Monitor logs for suspicious activities
- Configure firewall rules appropriately

---

## 📝 License

This project is part of an academic research initiative. For usage and distribution inquiries, please contact the team.

---

## 🙏 Acknowledgments

Special thanks to:
- The Wazuh community for their excellent SIEM platform
- Our professors and jury members for their guidance
- The open-source ML community for tools and resources

---

**🌟 The future of cybersecurity is AI-powered, and we're ready to face the challenge!** 💻✨
