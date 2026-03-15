"""
Test suite for Smart Health Assistant API
"""

import pytest
from fastapi.testclient import TestClient
import sys
import os

# Add backend directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'backend'))

from main import app

client = TestClient(app)


class TestHealthCheck:
    """Test health check endpoint"""
    
    def test_health_check(self):
        """Test GET / endpoint"""
        response = client.get("/")
        assert response.status_code == 200
        assert response.json() == {"message": "SRP Disease Prediction API running 🚀"}


class TestPredictionEndpoint:
    """Test disease prediction endpoint"""
    
    def test_valid_prediction(self):
        """Test prediction with valid symptoms"""
        symptoms = ["fever", "cough", "headache", "fatigue"]
        response = client.post("/predict", json={"symptoms": symptoms})
        
        assert response.status_code == 200
        data = response.json()
        
        # Check required fields
        assert "predicted_disease" in data
        assert "confidence" in data
        assert "recommendation" in data
        assert "drugs" in data
        assert "prediction_insights" in data
        
        # Check data types
        assert isinstance(data["predicted_disease"], str)
        assert isinstance(data["confidence"], (int, float))
        assert isinstance(data["drugs"], list)
        assert isinstance(data["prediction_insights"], list)
    
    def test_insufficient_symptoms(self):
        """Test prediction with insufficient symptoms"""
        symptoms = ["fever", "cough"]  # Only 2 symptoms
        response = client.post("/predict", json={"symptoms": symptoms})
        
        assert response.status_code == 200
        data = response.json()
        
        assert data["predicted_disease"] == "Uncertain"
        assert data["confidence"] == 0
        assert data["recommendation"] == "Select at least 3 symptoms"
        assert data["drugs"] == []
    
    def test_empty_symptoms(self):
        """Test prediction with empty symptoms list"""
        response = client.post("/predict", json={"symptoms": []})
        
        assert response.status_code == 200
        data = response.json()
        
        assert data["predicted_disease"] == "Uncertain"
        assert data["confidence"] == 0
        assert data["recommendation"] == "Select at least 3 symptoms"
    
    def test_invalid_request_format(self):
        """Test prediction with invalid request format"""
        response = client.post("/predict", json={"invalid_field": ["fever"]})
        
        assert response.status_code == 422  # Validation error
    
    def test_mental_health_symptoms(self):
        """Test prediction with mental health symptoms"""
        symptoms = ["anxiety", "depression", "insomnia", "panic attacks"]
        response = client.post("/predict", json={"symptoms": symptoms})
        
        assert response.status_code == 200
        data = response.json()
        
        # Should predict anxiety-related condition
        assert "anxiety" in data["predicted_disease"].lower() or \
               "depression" in data["predicted_disease"].lower()
    
    def test_prediction_insights_format(self):
        """Test that prediction insights have correct format"""
        symptoms = ["fever", "cough", "headache", "fatigue", "muscle pain"]
        response = client.post("/predict", json={"symptoms": symptoms})
        
        assert response.status_code == 200
        data = response.json()
        
        insights = data["prediction_insights"]
        assert len(insights) <= 5  # Top 5 predictions
        
        for insight in insights:
            assert "disease" in insight
            assert "probability" in insight
            assert isinstance(insight["disease"], str)
            assert isinstance(insight["probability"], (int, float))
            assert 0 <= insight["probability"] <= 100


class TestModelIntegration:
    """Test model integration and performance"""
    
    def test_model_consistency(self):
        """Test that same symptoms produce consistent results"""
        symptoms = ["fever", "cough", "headache"]
        
        # Make multiple requests
        responses = []
        for _ in range(3):
            response = client.post("/predict", json={"symptoms": symptoms})
            responses.append(response.json())
        
        # All responses should be identical
        for i in range(1, len(responses)):
            assert responses[0]["predicted_disease"] == responses[i]["predicted_disease"]
            assert responses[0]["confidence"] == responses[i]["confidence"]
    
    def test_confidence_scores(self):
        """Test that confidence scores are reasonable"""
        symptoms = ["fever", "cough", "headache", "fatigue"]
        response = client.post("/predict", json={"symptoms": symptoms})
        
        assert response.status_code == 200
        data = response.json()
        
        confidence = data["confidence"]
        assert 0 <= confidence <= 100
        
        # Check that insights are sorted by probability
        insights = data["prediction_insights"]
        probabilities = [insight["probability"] for insight in insights]
        assert probabilities == sorted(probabilities, reverse=True)


if __name__ == "__main__":
    pytest.main([__file__])