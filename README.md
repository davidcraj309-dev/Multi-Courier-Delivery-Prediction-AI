# 🚚 Multi-Courier Delivery Prediction AI

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Launch%20Application-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://multi-courier-delivery-prediction-ai-nzvsxkjx46mnbvbuc5ft2e.streamlit.app/)

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Scikit--learn-F7931E)
![Generative AI](https://img.shields.io/badge/Generative%20AI-OpenAI-412991)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20App-FF4B4B)
![API Integration](https://img.shields.io/badge/API-Shiprocket-2563EB)

## 🌐 Live Application

**[Launch Multi-Courier Delivery Prediction AI](https://multi-courier-delivery-prediction-ai-nzvsxkjx46mnbvbuc5ft2e.streamlit.app/)**

Explore delivery time predictions, bulk shipment analysis, and AI-powered logistics insights directly in your browser.

---

An end-to-end AI-powered logistics analytics application combining **Machine Learning, Shiprocket API Integration, and Generative AI** to predict courier delivery times and support intelligent shipping decisions.

## 📌 Project Overview

E-commerce businesses often face challenges in estimating delivery times, managing customer expectations, and selecting suitable courier partners.

This project demonstrates how Machine Learning can predict estimated delivery duration using shipment information, courier details, shipping costs, and geographical features.

The application integrates Generative AI to interpret delivery predictions and provide intelligent logistics decision support.

## 🏢 Business Problem

Traditional logistics operations face several challenges:

- Inaccurate delivery time estimation.
- Difficulty comparing multiple courier partners.
- Manual analysis of large shipment datasets.
- Limited insights into shipping performance.
- Difficulty communicating expected delivery times to customers.

## 💡 Proposed Solution

An AI-powered logistics platform that combines predictive Machine Learning, courier API integration, and Generative AI to support:

- Estimated delivery time prediction.
- Multi-courier analysis.
- Automated bulk shipment predictions.
- AI-generated logistics insights.
- Data-driven shipping decisions.

## 🚀 Key Features

- **Delivery Time Prediction** – Estimate shipment delivery duration in hours.
- **Multi-Courier Analysis** – Analyze different courier partners.
- **Shiprocket API Integration** – Retrieve courier-related shipping information.
- **Single Shipment Prediction** – Predict delivery time for an individual shipment.
- **Bulk Shipment Prediction** – Analyze multiple shipments using CSV files.
- **Generative AI Assistant** – Generate AI-powered logistics insights.
- **Interactive Web Application** – User-friendly Streamlit interface.
- **Model Comparison** – Evaluate multiple Machine Learning regression algorithms.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Pandas | Data preprocessing and analysis |
| NumPy | Numerical computations |
| Scikit-learn | Machine Learning regression |
| Shiprocket API | Courier and shipping information |
| OpenAI API | Generative AI assistant |
| Streamlit | Interactive web application |
| Joblib | Model serialization |
| Matplotlib | Data visualization |
| Git & GitHub | Version control |
| Streamlit Cloud | Cloud deployment |

## 📦 Dataset Features

The prediction workflow uses shipment-related information.

| Feature | Description |
|---|---|
| Pickup City | Shipment origin |
| Delivery City | Shipment destination |
| Pickup Pincode | Origin postal code |
| Delivery Pincode | Destination postal code |
| Package Weight | Shipment weight |
| Courier Partner | Selected logistics provider |
| COD | Cash on delivery information |
| Shipping Cost | Courier shipping charges |
| Delivery Time | Target variable measured in hours |

## 🧠 Machine Learning Models Explored

| Algorithm | Model Type |
|---|---|
| Decision Tree Regressor | Tree-based regression |
| K-Nearest Neighbors Regressor | Instance-based regression |
| Random Forest Regressor | Ensemble learning |
| Gradient Boosting Regressor | Boosting-based regression |

Multiple regression models were explored to identify a suitable approach for predicting courier delivery duration.

## 📊 Model Evaluation Metrics

| Metric | Purpose |
|---|---|
| MAE | Measures average absolute prediction error |
| MSE | Measures average squared prediction error |
| RMSE | Measures prediction error in the original target unit |
| R² Score | Measures the proportion of target variance explained by the model |

These evaluation metrics help compare model performance and select a suitable regression model.

## ⚙️ System Architecture

```mermaid
flowchart TD
    A[Shipment Information] --> B[Shiprocket API]
    B --> C[Courier and Shipping Data]
    C --> D[Data Preprocessing]
    D --> E[Feature Engineering]
    E --> F[Trained Regression Model]
    F --> G[Delivery Time Prediction]
    G --> H[Streamlit Application]
    G --> I[OpenAI Assistant]
    I --> J[AI-Powered Logistics Insights]
    J --> H
```

## 🔄 End-to-End Project Workflow

1. Collect courier and shipment data.
2. Perform exploratory data analysis.
3. Clean and preprocess the dataset.
4. Encode categorical features.
5. Split training and testing datasets.
6. Train multiple regression models.
7. Evaluate and compare model performance.
8. Select and serialize the model.
9. Integrate the trained model with Streamlit.
10. Integrate Generative AI for logistics assistance.
11. Deploy the application using Streamlit Cloud.

## 💻 Application Modules

### 1. Single Shipment Prediction

Allows users to enter shipment information and receive an estimated delivery duration.

**Input features:**

- Pickup city and pincode.
- Delivery city and pincode.
- Package weight.
- Courier partner.
- Shipping cost.
- COD information.

**Output:**

- Estimated delivery duration in hours.

### 2. Bulk Shipment Prediction

Allows users to upload shipment datasets in CSV format and generate delivery predictions for multiple orders.

This module reduces the need to manually analyze individual shipments.

### 3. Courier API Integration

Integrates the Shiprocket API to retrieve courier-related shipping information and support logistics analysis.

### 4. Generative AI Assistant

Uses OpenAI to provide natural-language insights based on available shipment information and prediction results.

The assistant supports:

- Delivery prediction interpretation.
- Logistics insights.
- Shipment-related analysis.
- Shipping decision support.

## 🤖 Generative AI Workflow

```mermaid
flowchart LR
    A[Shipment Data] --> B[ML Prediction]
    B --> C[Prompt Engineering]
    C --> D[OpenAI LLM]
    D --> E[Logistics Insights]
    E --> F[Streamlit Dashboard]
```

The Machine Learning model generates numerical predictions, while Generative AI helps explain the results in natural language.

## 📂 Project Structure

```text
Multi-Courier-Delivery-Prediction-AI/
│
├── data/
│   └── Shipment datasets
│
├── models/
│   ├── courier_delivery_prediction_model.pkl
│   └── model_features.pkl
│
├── notebooks/
│   └── Model training notebooks
│
├── src/
│   ├── __init__.py
│   ├── shiprocket_api.py
│   └── prediction.py
│
├── assets/
├── tests/
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 🚀 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/davidcraj309-dev/Multi-Courier-Delivery-Prediction-AI.git
```

### Step 2: Navigate to the Project

```bash
cd Multi-Courier-Delivery-Prediction-AI
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure API Credentials

Create a `.env` file in the project root directory.

```env
OPENAI_API_KEY=your_openai_api_key
```

Configure Shiprocket credentials according to the API integration module.

For cloud deployment, store credentials securely using Streamlit Secrets.

**Never commit API credentials or `.env` files to GitHub.**

### Step 6: Run the Application

```bash
streamlit run app.py
```

Open the local application in your browser:

```text
http://localhost:8501
```

## ☁️ Cloud Deployment

The application is hosted using Streamlit Cloud.

**Deployment Platform:** Streamlit Community Cloud

**Live Application:**

[https://multi-courier-delivery-prediction-ai-nzvsxkjx46mnbvbuc5ft2e.streamlit.app/](https://multi-courier-delivery-prediction-ai-nzvsxkjx46mnbvbuc5ft2e.streamlit.app/)

## 🏭 Real-World Business Applications

| Business Area | Application |
|---|---|
| E-commerce | Estimated order delivery prediction |
| Logistics | Courier performance analysis |
| Supply Chain | Shipment planning |
| Customer Support | Expected delivery communication |
| Operations | Bulk shipment analysis |
| Business Analytics | Data-driven logistics insights |

## 📈 Potential Business Value

- Reduce manual shipment analysis.
- Improve delivery time estimation.
- Support courier partner comparison.
- Improve customer delivery communication.
- Enable data-driven logistics decisions.
- Simplify logistics insights using Generative AI.

## 🎯 Technical Skills Demonstrated

### Programming and Data Analytics

- Python Programming
- Pandas and NumPy
- Exploratory Data Analysis
- Data Cleaning and Preprocessing
- Data Visualization

### Machine Learning

- Supervised Learning
- Regression Algorithms
- Feature Engineering
- Model Training
- Model Comparison
- Model Evaluation
- Model Serialization

### Generative AI

- Large Language Model Integration
- OpenAI API Integration
- Prompt Engineering
- AI-Powered Business Insights

### Software Development and Deployment

- REST API Integration
- Streamlit Application Development
- Modular Python Development
- Secure Credential Management
- Git and GitHub
- Cloud Deployment

## 🔮 Future Enhancements

- Real-time shipment tracking.
- Intelligent courier recommendation.
- Delivery delay classification.
- Shipping cost optimization.
- Explainable AI using SHAP.
- FastAPI backend integration.
- PostgreSQL database integration.
- Agentic AI for logistics automation.
- Automated customer delivery notifications.
- Advanced logistics analytics dashboard.

## ⚠️ Project Limitations

Delivery predictions depend on the quality and availability of shipment data.

Actual delivery times may vary due to:

- Traffic conditions.
- Weather conditions.
- Operational delays.
- Courier service availability.
- Unexpected shipment disruptions.

Generative AI insights should be treated as decision-support information rather than guaranteed operational recommendations.

This project is a portfolio prototype designed to demonstrate AI-powered logistics prediction and intelligent decision support.

## 👨‍💻 Developer

### David Chinnappa Raj

**Aspiring Generative AI Developer**

Focused on building real-world AI-powered business applications using Python, Machine Learning, Deep Learning, Generative AI, and API integrations.

**GitHub:** [davidcraj309-dev](https://github.com/davidcraj309-dev)

## ⭐ Support

If you find this project useful, consider giving the repository a star.

---

**Combining Machine Learning, Generative AI, and logistics intelligence to support smarter delivery decisions.**
