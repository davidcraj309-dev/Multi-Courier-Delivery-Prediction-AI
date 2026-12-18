# 🚚 Multi-Courier Delivery Prediction AI

An AI-powered logistics analytics application that combines **Machine Learning, Shiprocket API integration, and Generative AI** to predict courier delivery times and support intelligent shipping decisions.

## 📌 Project Overview

E-commerce businesses often face challenges in estimating delivery times and selecting suitable courier partners.

This project demonstrates how Machine Learning can predict estimated delivery duration using shipment information, courier details, shipping costs, and geographical features.

The application integrates Generative AI to support the interpretation of delivery predictions and logistics decision-making.

## 🚀 Key Features

- **Delivery Time Prediction** – Estimate shipment delivery duration in hours.
- **Multi-Courier Analysis** – Analyze different courier partners.
- **Shiprocket API Integration** – Retrieve courier-related shipping information.
- **Single Shipment Prediction** – Predict delivery time for an individual shipment.
- **Bulk Shipment Prediction** – Analyze multiple shipments using CSV files.
- **Generative AI Assistant** – Provide AI-powered logistics insights.
- **Interactive Web Application** – User-friendly Streamlit interface.
- **Model Comparison** – Evaluate multiple machine learning regression algorithms.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Pandas | Data preprocessing and analysis |
| NumPy | Numerical computations |
| Scikit-learn | Machine learning regression |
| Shiprocket API | Courier and shipping information |
| OpenAI API | Generative AI assistant |
| Streamlit | Interactive web application |
| Joblib | Model serialization |
| Matplotlib | Data visualization |
| Git & GitHub | Version control |
| Streamlit Cloud | Cloud deployment |

## 📦 Dataset Features

The prediction workflow uses shipment-related information such as:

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
7. Compare model performance.
8. Serialize the selected model.
9. Integrate the model with Streamlit.
10. Integrate Generative AI for logistics assistance.
11. Deploy the web application.

## 💻 Application Modules

### 1. Single Shipment Prediction

Allows users to enter shipment information and receive an estimated delivery duration.

### 2. Bulk Shipment Prediction

Allows users to upload shipment datasets and generate delivery predictions for multiple orders.

### 3. Courier API Integration

Integrates Shiprocket API to retrieve courier-related shipping information.

### 4. Generative AI Assistant

Uses OpenAI to provide natural-language insights based on available shipment information and prediction results.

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

### Clone the Repository

```bash
git clone https://github.com/davidcraj309-dev/Multi-Courier-Delivery-Prediction-AI.git
```

### Navigate to the Project

```bash
cd Multi-Courier-Delivery-Prediction-AI
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure API Credentials

Configure your OpenAI and Shiprocket credentials using environment variables in a local `.env` file.

```env
OPENAI_API_KEY=your_openai_api_key
```

Configure Shiprocket credentials according to the API integration module.

For cloud deployment, store credentials securely using Streamlit Secrets.

Never commit API credentials to GitHub.

### Run the Application

```bash
streamlit run app.py
```

## 🏢 Real-World Business Applications

- E-commerce logistics management
- Courier partner analysis
- Estimated delivery time prediction
- Shipment planning
- Customer delivery communication
- Logistics decision support
- Supply chain analytics

## 🎯 Technical Skills Demonstrated

- Python Programming
- Machine Learning
- Regression Algorithms
- Exploratory Data Analysis
- Feature Engineering
- Model Selection and Evaluation
- REST API Integration
- Generative AI
- Prompt Engineering
- LLM Integration
- Model Serialization
- Streamlit Application Development
- Secure Credential Management
- Git and GitHub
- Cloud Deployment

## 🔮 Future Enhancements

- Real-time shipment tracking
- Intelligent courier recommendation
- Delivery delay classification
- Shipping cost optimization
- Explainable AI using SHAP
- FastAPI backend integration
- PostgreSQL database integration
- Agentic AI for logistics automation
- Automated customer delivery notifications

## ⚠️ Project Limitations

Delivery predictions depend on the quality and availability of shipment data. Actual delivery times may vary due to traffic, weather, operational delays, and courier service conditions.

This project is a portfolio prototype intended to demonstrate AI-powered logistics prediction and decision support.

## 👨‍💻 Developer

**David Chinnappa Raj**

Aspiring Generative AI Developer

Focused on building AI-powered business applications using Python, Machine Learning, Generative AI, and API integrations.

**GitHub:** [davidcraj309-dev](https://github.com/davidcraj309-dev)

---

*Combining Machine Learning, Generative AI, and logistics intelligence to support smarter delivery decisions.*
