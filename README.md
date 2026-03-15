# 🏥 Smart Health Assistant

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.68+-green.svg)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-18+-blue.svg)](https://reactjs.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> An intelligent healthcare system that predicts diseases based on symptoms and recommends appropriate medications using advanced machine learning algorithms.

## 📋 Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [Machine Learning Models](#machine-learning-models)
- [Model Performance](#model-performance)
- [Dataset Description](#dataset-description)
- [Technology Stack](#technology-stack)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [API Documentation](#api-documentation)
- [Future Improvements](#future-improvements)
- [Contributing](#contributing)
- [License](#license)
- [Author](#author)

## 🎯 Overview

The Smart Health Assistant is a comprehensive healthcare prediction system that leverages multiple machine learning algorithms to provide accurate disease predictions based on user-reported symptoms. The system combines the power of ensemble learning with an intuitive web interface to deliver reliable health insights and medication recommendations.

### 🌟 Key Features

- **Multi-Model Ensemble**: Combines 5 different ML algorithms for robust predictions
- **Symptom-Based Diagnosis**: Predicts diseases from a comprehensive symptom database
- **Drug Recommendation**: Suggests appropriate medications based on predicted conditions
- **Interactive Web Interface**: User-friendly React frontend for seamless interaction
- **Real-time Predictions**: Fast API responses with confidence scores
- **Comprehensive Coverage**: Supports 377+ symptoms and 160K+ drug records

## 🤖 Machine Learning Models

Our system employs an ensemble of five state-of-the-art machine learning algorithms:

| Model | Algorithm Type | Use Case |
|-------|---------------|----------|
| **Random Forest** | Ensemble Learning | Baseline model with feature importance |
| **Naive Bayes** | Probabilistic | Fast predictions with probability estimates |
| **Support Vector Machine** | Kernel-based | High-dimensional pattern recognition |
| **Neural Network** | Deep Learning | Complex pattern learning |
| **XGBoost** | Gradient Boosting | Advanced ensemble with regularization |

### 🎯 Model Performance

| Model | Accuracy | F1-Score | Training Time | Inference Speed |
|-------|----------|----------|---------------|-----------------|
| **SVM** | **85.99%** | **86.01%** | Medium | Fast |
| **Neural Network** | 85.50% | 85.51% | High | Medium |
| **Naive Bayes** | 84.55% | 83.89% | Low | Very Fast |
| **XGBoost** | 84.30% | 84.12% | High | Fast |
| **Random Forest** | 59.99% | 60.83% | Medium | Fast |

> **Note**: SVM achieved the highest performance with 85.99% accuracy and 86.01% F1-score.

## 📊 Dataset Description

### Primary Datasets

1. **Symptom-Disease Dataset**
   - **Size**: 377 unique symptoms
   - **Diseases**: 41 different conditions
   - **Format**: Binary encoded symptom matrix
   - **Source**: Medical symptom databases

2. **Drug Recommendation Dataset**
   - **Size**: 161,297 drug records
   - **Features**: Drug names, conditions, dosages
   - **Coverage**: Comprehensive pharmaceutical database
   - **Format**: CSV with structured medical data

### Data Preprocessing

- Binary encoding of symptoms (0/1 matrix)
- Text normalization and standardization
- Missing value imputation
- Feature scaling for neural networks
- Cross-validation splits (80/20)

## 🛠️ Technology Stack

### Backend
- **FastAPI**: High-performance API framework
- **Python 3.8+**: Core programming language
- **Scikit-learn**: Machine learning algorithms
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computing
- **Joblib**: Model serialization

### Frontend
- **React 18**: Modern UI framework
- **Vite**: Fast build tool and dev server
- **CSS3**: Responsive styling
- **Axios**: HTTP client for API calls

### Deployment
- **Uvicorn**: ASGI server for FastAPI
- **CORS**: Cross-origin resource sharing
- **Docker**: Containerization (optional)

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher
- npm or yarn package manager

### Backend Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/smart-health-assistant.git
   cd smart-health-assistant
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Python dependencies**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

4. **Start the backend server**
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

### Frontend Setup

1. **Install Node.js dependencies**
   ```bash
   cd frontend
   npm install
   ```

2. **Start the development server**
   ```bash
   npm run dev
   ```

3. **Access the application**
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

## 💻 Usage

### Web Interface

1. **Navigate** to http://localhost:5173
2. **Select symptoms** from the comprehensive list
3. **Submit** your symptom selection
4. **View results** including:
   - Predicted disease with confidence score
   - Top 5 alternative predictions
   - Recommended medications
   - Treatment suggestions

### API Usage

```python
import requests

# Predict disease from symptoms
response = requests.post(
    "http://localhost:8000/predict",
    json={"symptoms": ["fever", "cough", "headache"]}
)

result = response.json()
print(f"Predicted Disease: {result['predicted_disease']}")
print(f"Confidence: {result['confidence']}%")
```

## 📁 Project Structure

```
smart-health-assistant/
├── backend/
│   ├── data/
│   │   ├── disease_drug_dataset.csv
│   │   └── Final_Augmented_dataset_Diseases_and_Symptoms.csv
│   ├── models/
│   │   ├── disease_prediction_model.pkl
│   │   ├── naive_bayes_model.pkl
│   │   ├── svm_model.pkl
│   │   ├── nn_model.pkl
│   │   ├── xgb_model.pkl
│   │   └── feature_names.pkl
│   ├── main.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── api/
│   │   └── assets/
│   ├── public/
│   ├── package.json
│   └── vite.config.js
├── notebooks/
│   └── srp_disease_prediction.ipynb
├── docs/
│   └── API_Documentation.md
├── tests/
│   ├── test_models.py
│   └── test_api.py
├── README.md
├── requirements.txt
└── LICENSE
```

## 📚 API Documentation

### Endpoints

#### `GET /`
- **Description**: Health check endpoint
- **Response**: API status message

#### `POST /predict`
- **Description**: Predict disease from symptoms
- **Request Body**:
  ```json
  {
    "symptoms": ["fever", "cough", "headache"]
  }
  ```
- **Response**:
  ```json
  {
    "predicted_disease": "Common Cold",
    "confidence": 85.5,
    "recommendation": "Drugs found",
    "drugs": ["Paracetamol", "Ibuprofen"],
    "prediction_insights": [...]
  }
  ```

## 🔮 Future Improvements

- [ ] **Enhanced Models**: Implement transformer-based models for better accuracy
- [ ] **Real-time Learning**: Add online learning capabilities
- [ ] **Mobile App**: Develop React Native mobile application
- [ ] **Voice Input**: Integrate speech-to-text for symptom input
- [ ] **Multilingual Support**: Add support for multiple languages
- [ ] **Doctor Integration**: Connect with healthcare professionals
- [ ] **Medical History**: Implement patient history tracking
- [ ] **Severity Assessment**: Add symptom severity analysis
- [ ] **Drug Interactions**: Check for medication conflicts
- [ ] **Deployment**: Deploy on cloud platforms (AWS/GCP/Azure)

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**[Your Name]**
- 🎓 Master of Computer Applications (MCA) Final Year
- 🏫 [Your University Name]
- 📧 Email: [your.email@example.com]
- 💼 LinkedIn: [Your LinkedIn Profile]
- 🐙 GitHub: [@yourusername](https://github.com/yourusername)

---

<div align="center">
  <p>⭐ Star this repository if you found it helpful!</p>
  <p>Made with ❤️ for healthcare innovation</p>
</div>