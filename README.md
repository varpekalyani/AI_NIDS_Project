# AI-Based Network Intrusion Detection System (NIDS)

This project uses Machine Learning to detect malicious network traffic and classify risk levels in real time. Built with Python and Streamlit, it provides an interactive 
dashboard for training models and monitoring network behavior.

## 🔍 Features
- Real-time classification of network traffic as **Normal** or **Malicious**
- Risk level assessment for detected threats
- Adjustable model settings (training split, number of trees)
- High accuracy using Random Forest (99.83% on CICIDS2017 dataset)
- Streamlit dashboard for interactive monitoring

## ⚙️ Technologies Used
- **Python**, **Pandas**, **NumPy**
- **Scikit-learn** for ML model (Random Forest)
- **Streamlit** for web-based dashboard
- **CICIDS2017** dataset for training and evaluation

## 🚀 How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com/varpekalyani/AI_NIDS_Project.git
   cd AI_NIDS_Project
   '''
2.Install dependencies:
pip install -r requirements.txt

3.Launch the Streamlit app:
streamlit run NIDS_main.py

📊 Results- Accuracy: 99.83%
- Total Records: 3000
- Model detects multiple attack types including DoS, phishing, and malware injection
  
## 📁 Project StructureAI_NIDS_Project/
│
├── NIDS_main.py          # Main Streamlit app
├── requirements.txt      # Python dependencies
├── README.md             # Project overview
└── images/               # Screenshots and visual assets

## 👩‍💻 Author Kalyani Varpe
Third-year Computer Engineering Student
Passionate about cybersecurity, AI, and practical learning

