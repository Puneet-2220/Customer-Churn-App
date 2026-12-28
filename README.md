# Customer Churn Prediction

Streamlit app for predicting telecom customer churn using a trained Scikit-learn preprocessing + XGBoost pipeline (`churn_model_pipeline.pkl`) with SHAP explanations.

- [Live Demo](https://customer-churn-app-9turti68mlsgogq4bnddpp.streamlit.app/)

## Setup

```bash
git clone https://github.com/Puneet-2220/Customer-Churn-App.git
cd Customer-Churn-App
pip install -r requirements.txt
streamlit run app.py
```

## Notes
- Pipeline: loads a serialized Scikit-learn preprocessing and XGBoost model saved with `joblib` (`churn_model_pipeline.pkl`).
- App flow: takes customer account, service, and contract details from the sidebar, returns churn probability and risk level (Low / High), shows SHAP feature contributions, and suggests retention actions based on the predicted risk.
- Files: `app.py`, `churn_model_pipeline.pkl`, `requirements.txt`, `README.md`.
- Stack: Python, XGBoost, Scikit-learn, SHAP, Pandas, NumPy, Joblib, Streamlit.

## Author
**Puneet**
- GitHub: [Puneet-2220](https://github.com/Puneet-2220)
- LinkedIn: [Mr-Puneet](https://www.linkedin.com/in/mr-puneet-51a6bb220/)
- Hugging Face: [TechPuneet2220](https://huggingface.co/TechPuneet2220) 
