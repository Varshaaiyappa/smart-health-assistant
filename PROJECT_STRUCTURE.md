# Smart Health Assistant - Project Structure

## 📁 Complete Project Structure

```
smart-health-assistant/
├── 📄 README.md                          # Main project documentation
├── 📄 LICENSE                            # MIT License
├── 📄 .gitignore                         # Git ignore rules
├── 📄 requirements.txt                   # Python dependencies
├── 📄 docker-compose.yml                 # Docker orchestration
├── 📄 CONTRIBUTING.md                     # Contribution guidelines
├── 📄 PROJECT_STRUCTURE.md               # This file
│
├── 📂 backend/                           # FastAPI Backend
│   ├── 📄 main.py                        # Main FastAPI application
│   ├── 📄 requirements.txt               # Backend dependencies
│   ├── 📄 Dockerfile                     # Backend Docker config
│   ├── 📂 data/                          # Dataset files
│   │   ├── 📄 disease_drug_dataset.csv
│   │   └── 📄 Final_Augmented_dataset_Diseases_and_Symptoms.csv
│   ├── 📂 models/                        # Trained ML models
│   │   ├── 📄 disease_prediction_model.pkl    # Random Forest
│   │   ├── 📄 naive_bayes_model.pkl           # Naive Bayes
│   │   ├── 📄 svm_model.pkl                   # Support Vector Machine
│   │   ├── 📄 nn_model.pkl                    # Neural Network
│   │   ├── 📄 xgb_model.pkl                   # XGBoost
│   │   └── 📄 feature_names.pkl               # Feature names
│   └── 📂 __pycache__/                   # Python cache (auto-generated)
│
├── 📂 frontend/                          # React Frontend
│   ├── 📄 package.json                   # Node.js dependencies
│   ├── 📄 package-lock.json              # Dependency lock file
│   ├── 📄 vite.config.js                 # Vite configuration
│   ├── 📄 index.html                     # Main HTML file
│   ├── 📄 eslint.config.js               # ESLint configuration
│   ├── 📄 README.md                      # Frontend documentation
│   ├── 📄 .gitignore                     # Frontend git ignore
│   ├── 📄 Dockerfile                     # Frontend Docker config
│   ├── 📂 public/                        # Static assets
│   │   └── 📄 vite.svg
│   ├── 📂 src/                           # Source code
│   │   ├── 📄 main.jsx                   # React entry point
│   │   ├── 📄 App.jsx                    # Main App component
│   │   ├── 📄 App.css                    # App styles
│   │   ├── 📄 index.css                  # Global styles
│   │   ├── 📂 components/                # React components
│   │   │   ├── 📄 SymptomForm.jsx        # Symptom selection form
│   │   │   ├── 📄 SymptomForm.css        # Form styles
│   │   │   ├── 📄 ResultCard.jsx         # Results display
│   │   │   └── 📄 ResultCard.css         # Results styles
│   │   ├── 📂 pages/                     # Page components
│   │   │   ├── 📄 Home.jsx               # Home page
│   │   │   └── 📄 Home.css               # Home page styles
│   │   ├── 📂 api/                       # API integration
│   │   │   └── 📄 predict.js             # Prediction API calls
│   │   └── 📂 assets/                    # Static assets
│   │       └── 📄 react.svg
│   └── 📂 node_modules/                  # Node.js packages (auto-generated)
│
├── 📂 notebook/                          # Jupyter Notebooks
│   └── 📄 srp_disease_prediction.ipynb   # Model training notebook
│
├── 📂 docs/                              # Documentation
│   ├── 📄 API_Documentation.md           # API reference
│   └── 📄 DEPLOYMENT.md                  # Deployment guide
│
├── 📂 tests/                             # Test suite
│   ├── 📄 test_api.py                    # API endpoint tests
│   └── 📄 test_models.py                 # Model functionality tests
│
└── 📂 .vscode/                           # VS Code settings (optional)
    └── 📄 settings.json
```

## 📋 File Descriptions

### Root Level Files

| File | Purpose |
|------|---------|
| `README.md` | Main project documentation with setup instructions |
| `LICENSE` | MIT License for open source distribution |
| `.gitignore` | Specifies files to ignore in version control |
| `requirements.txt` | Complete Python dependency list |
| `docker-compose.yml` | Multi-container Docker configuration |
| `CONTRIBUTING.md` | Guidelines for project contributors |

### Backend Structure

| Directory/File | Purpose |
|----------------|---------|
| `backend/main.py` | FastAPI application with ML model integration |
| `backend/data/` | Training datasets and data files |
| `backend/models/` | Serialized machine learning models |
| `backend/requirements.txt` | Backend-specific Python dependencies |
| `backend/Dockerfile` | Docker configuration for backend service |

### Frontend Structure

| Directory/File | Purpose |
|----------------|---------|
| `frontend/src/components/` | Reusable React components |
| `frontend/src/pages/` | Page-level React components |
| `frontend/src/api/` | API integration and HTTP client code |
| `frontend/package.json` | Node.js dependencies and scripts |
| `frontend/vite.config.js` | Vite build tool configuration |

### Documentation

| File | Purpose |
|------|---------|
| `docs/API_Documentation.md` | Complete API reference and examples |
| `docs/DEPLOYMENT.md` | Deployment guides for various platforms |

### Testing

| File | Purpose |
|------|---------|
| `tests/test_api.py` | API endpoint and integration tests |
| `tests/test_models.py` | Machine learning model unit tests |

## 🔧 Key Technologies by Directory

### Backend (`/backend`)
- **FastAPI**: Modern Python web framework
- **Scikit-learn**: Machine learning algorithms
- **Pandas**: Data manipulation
- **NumPy**: Numerical computing
- **Joblib**: Model serialization
- **Uvicorn**: ASGI server

### Frontend (`/frontend`)
- **React 18**: UI framework
- **Vite**: Build tool and dev server
- **CSS3**: Styling and responsive design
- **Axios**: HTTP client for API calls

### Development & Deployment
- **Docker**: Containerization
- **pytest**: Testing framework
- **Git**: Version control
- **GitHub Actions**: CI/CD (optional)

## 🚀 Quick Start Commands

```bash
# Clone and setup
git clone <repository-url>
cd smart-health-assistant

# Backend (Terminal 1)
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Frontend (Terminal 2)
cd frontend
npm install
npm run dev

# Docker (Alternative)
docker-compose up --build
```

## 📊 Model Files Overview

| Model File | Algorithm | Size | Purpose |
|------------|-----------|------|---------|
| `disease_prediction_model.pkl` | Random Forest | ~MB | Baseline ensemble model |
| `naive_bayes_model.pkl` | Naive Bayes | ~MB | Fast probabilistic predictions |
| `svm_model.pkl` | Support Vector Machine | ~MB | High-accuracy classification |
| `nn_model.pkl` | Neural Network | ~MB | Deep learning approach |
| `xgb_model.pkl` | XGBoost | ~MB | Gradient boosting ensemble |
| `feature_names.pkl` | - | ~KB | Symptom feature names |

## 🔄 Data Flow

1. **User Input**: Symptoms selected in React frontend
2. **API Call**: Frontend sends POST request to `/predict`
3. **Processing**: Backend encodes symptoms and runs ensemble prediction
4. **Model Inference**: All 5 models generate probability scores
5. **Ensemble**: Average probabilities for final prediction
6. **Drug Lookup**: Match predicted disease to medication database
7. **Response**: Return prediction, confidence, and drug recommendations
8. **Display**: Frontend shows results in user-friendly format

## 🎯 Development Workflow

1. **Model Development**: Jupyter notebook for experimentation
2. **Backend Development**: FastAPI for model serving
3. **Frontend Development**: React for user interface
4. **Testing**: Automated tests for reliability
5. **Documentation**: Comprehensive guides and API docs
6. **Deployment**: Docker containers for easy deployment

This structure follows industry best practices for ML projects with clear separation of concerns, comprehensive testing, and production-ready deployment configurations.