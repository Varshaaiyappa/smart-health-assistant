# API Documentation

## Smart Health Assistant API

### Base URL
```
http://localhost:8000
```

### Authentication
Currently, no authentication is required for API access.

## Endpoints

### 1. Health Check

**GET** `/`

Returns the API status and basic information.

**Response:**
```json
{
  "message": "SRP Disease Prediction API running 🚀"
}
```

### 2. Disease Prediction

**POST** `/predict`

Predicts diseases based on provided symptoms.

**Request Body:**
```json
{
  "symptoms": ["fever", "cough", "headache", "fatigue"]
}
```

**Parameters:**
- `symptoms` (array): List of symptom strings (minimum 3 required)

**Response:**
```json
{
  "predicted_disease": "Common Cold",
  "confidence": 85.5,
  "recommendation": "Drugs found",
  "drugs": [
    "Paracetamol",
    "Ibuprofen",
    "Dextromethorphan",
    "Pseudoephedrine",
    "Loratadine"
  ],
  "prediction_insights": [
    {
      "disease": "Common Cold",
      "probability": 85.5
    },
    {
      "disease": "Flu",
      "probability": 78.2
    },
    {
      "disease": "Sinusitis",
      "probability": 65.8
    },
    {
      "disease": "Bronchitis",
      "probability": 52.3
    },
    {
      "disease": "Pneumonia",
      "probability": 45.1
    }
  ]
}
```

**Error Responses:**

- **400 Bad Request**: Invalid input or insufficient symptoms
```json
{
  "predicted_disease": "Uncertain",
  "confidence": 0,
  "recommendation": "Select at least 3 symptoms",
  "drugs": [],
  "prediction_insights": []
}
```

## Available Symptoms

The API supports 377 different symptoms. Some common examples include:

- fever
- cough
- headache
- fatigue
- nausea
- vomiting
- diarrhea
- chest pain
- shortness of breath
- dizziness
- muscle pain
- joint pain
- sore throat
- runny nose
- loss of appetite

## Model Information

The API uses an ensemble of 5 machine learning models:
1. Random Forest
2. Naive Bayes
3. Support Vector Machine (SVM)
4. Neural Network
5. XGBoost

The final prediction is based on the average probability scores from all models.

## Rate Limiting

Currently, no rate limiting is implemented. For production use, consider implementing appropriate rate limiting.

## CORS Policy

The API allows cross-origin requests from:
- `http://localhost:5173` (development frontend)

## Error Handling

All endpoints return appropriate HTTP status codes:
- `200`: Success
- `400`: Bad Request (invalid input)
- `422`: Validation Error
- `500`: Internal Server Error