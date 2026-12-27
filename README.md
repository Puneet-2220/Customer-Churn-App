Telco Customer Churn Prediction App:

An end-to-end Machine Learning web application that predicts whether a telecom customer is likely to churn based on their account details, service usage, and contract type. Built using XGBoost, Scikit-learn, SHAP, and deployed live on Streamlit Community Cloud.

Live Demo:
👉 **[Click here to open the Live App](https://customer-churn-app-9turti68mlsgogq4bnddpp.streamlit.app/)**

Project Overview:
Customer retention is one of the biggest challenges for telecom companies. This project analyzes customer behavior and builds a classification pipeline to identify high-risk customers before they leave, enabling targeted retention strategies.

Key Features:
Interactive Input Sidebar: Enter customer details (gender, tenure, contract type, internet service, monthly charges, etc.) to get real-time predictions.
Instant Churn Probability: Displays exact churn probability percentage and risk level (Low / High Churn Risk).
Actionable Business Suggestions: Provides retention recommendations based on the predicted risk.
Explainable AI (SHAP): Understand which features contribute most to customer churn.
Full ML Pipeline: Uses a serialized Scikit-learn preprocessing + XGBoost pipeline (churn_model_pipeline.pkl) saved with joblib.

Tech Stack:
Language: Python
Machine Learning: XGBoost, Scikit-learn
Explainability: SHAP
Data Handling: Pandas, NumPy
Model Serialization: Joblib
Web App & Deployment: Streamlit, Streamlit Community Cloud

📂 Repository Structure:
Customer-Churn-App/
├── app.py                      # Streamlit web application
├── churn_model_pipeline.pkl    # Trained ML pipeline (preprocessing + model)
├── requirements.txt            # Pinned Python dependencies
└── README.md                   # Project documentation


💻 Run Locally:
Clone this repository:
git clone https://github.com/Puneet-2220/Customer-Churn-App.git

Install dependencies:
pip install -r requirements.txt

Run the Streamlit app:
streamlit run app.py


👨‍💻 Author
Puneet 
Final-Year AI & Data Science Student
## [GitHub Profile: Puneet-2220](https://github.com/Puneet-2220) |
## [Linkdin Profile: Mr-Puneet](https://www.linkedin.com/in/mr-puneet-51a6bb220/)
