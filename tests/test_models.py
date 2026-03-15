"""
Test suite for machine learning models
"""

import pytest
import numpy as np
import pandas as pd
import joblib
import os
import sys

# Add backend directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'backend'))

from main import (
    encode_symptoms, 
    hybrid_predict_top5, 
    SYMPTOMS,
    model, nb_model, svm_model, nn_model, xgb_model
)


class TestSymptomEncoding:
    """Test symptom encoding functionality"""
    
    def test_encode_symptoms_basic(self):
        """Test basic symptom encoding"""
        symptoms = ["fever", "cough", "headache"]
        encoded = encode_symptoms(symptoms)
        
        assert encoded.shape == (1, len(SYMPTOMS))
        assert encoded.dtype == np.int8
        assert np.all((encoded == 0) | (encoded == 1))  # Only 0s and 1s
    
    def test_encode_symptoms_normalization(self):
        """Test symptom normalization in encoding"""
        symptoms1 = ["fever", "cough"]
        symptoms2 = ["FEVER", "Cough"]
        symptoms3 = ["fever ", " cough"]
        
        encoded1 = encode_symptoms(symptoms1)
        encoded2 = encode_symptoms(symptoms2)
        encoded3 = encode_symptoms(symptoms3)
        
        np.testing.assert_array_equal(encoded1, encoded2)
        np.testing.assert_array_equal(encoded1, encoded3)
    
    def test_encode_empty_symptoms(self):
        """Test encoding with empty symptoms list"""
        encoded = encode_symptoms([])
        
        assert encoded.shape == (1, len(SYMPTOMS))
        assert np.all(encoded == 0)  # All zeros
    
    def test_encode_unknown_symptoms(self):
        """Test encoding with unknown symptoms"""
        symptoms = ["unknown_symptom", "fever", "another_unknown"]
        encoded = encode_symptoms(symptoms)
        
        # Should still work, unknown symptoms ignored
        assert encoded.shape == (1, len(SYMPTOMS))
        assert np.sum(encoded) >= 1  # At least fever should be encoded


class TestModelLoading:
    """Test that all models are loaded correctly"""
    
    def test_all_models_loaded(self):
        """Test that all required models are loaded"""
        models = [model, nb_model, svm_model, nn_model, xgb_model]
        
        for m in models:
            assert m is not None
            assert hasattr(m, 'predict')
            assert hasattr(m, 'predict_proba')
    
    def test_model_classes_consistency(self):
        """Test that all models have consistent class labels"""
        X_dummy = np.zeros((1, len(SYMPTOMS)))
        
        # Get classes from all models
        rf_classes = model.classes_
        nb_classes = nb_model.classes_
        svm_classes = svm_model.classes_
        nn_classes = nn_model.classes_
        xgb_classes = xgb_model.classes_
        
        # All should have same classes (order might differ)
        assert set(rf_classes) == set(nb_classes)
        assert set(rf_classes) == set(svm_classes)
        assert set(rf_classes) == set(nn_classes)
        assert set(rf_classes) == set(xgb_classes)


class TestHybridPrediction:
    """Test hybrid prediction functionality"""
    
    def test_hybrid_predict_output_format(self):
        """Test that hybrid prediction returns correct format"""
        X = np.random.randint(0, 2, (1, len(SYMPTOMS)))
        results = hybrid_predict_top5(X)
        
        assert isinstance(results, list)
        assert len(results) == 5  # Top 5 predictions
        
        for result in results:
            assert isinstance(result, dict)
            assert "disease" in result
            assert "probability" in result
            assert isinstance(result["disease"], str)
            assert isinstance(result["probability"], (int, float))
    
    def test_hybrid_predict_probability_range(self):
        """Test that probabilities are in valid range"""
        X = np.random.randint(0, 2, (1, len(SYMPTOMS)))
        results = hybrid_predict_top5(X)
        
        for result in results:
            prob = result["probability"]
            assert 0 <= prob <= 100
    
    def test_hybrid_predict_sorted_output(self):
        """Test that results are sorted by probability"""
        X = np.random.randint(0, 2, (1, len(SYMPTOMS)))
        results = hybrid_predict_top5(X)
        
        probabilities = [r["probability"] for r in results]
        assert probabilities == sorted(probabilities, reverse=True)
    
    def test_hybrid_predict_consistency(self):
        """Test that same input produces same output"""
        X = np.random.randint(0, 2, (1, len(SYMPTOMS)))
        
        results1 = hybrid_predict_top5(X)
        results2 = hybrid_predict_top5(X)
        
        assert results1 == results2


class TestModelPerformance:
    """Test model performance characteristics"""
    
    def test_model_prediction_speed(self):
        """Test that models predict within reasonable time"""
        import time
        
        X = np.random.randint(0, 2, (100, len(SYMPTOMS)))
        
        start_time = time.time()
        for i in range(100):
            _ = hybrid_predict_top5(X[i:i+1])
        end_time = time.time()
        
        avg_time = (end_time - start_time) / 100
        assert avg_time < 1.0  # Should predict in less than 1 second
    
    def test_model_memory_usage(self):
        """Test that models don't use excessive memory"""
        import psutil
        import os
        
        process = psutil.Process(os.getpid())
        initial_memory = process.memory_info().rss
        
        # Make many predictions
        X = np.random.randint(0, 2, (1, len(SYMPTOMS)))
        for _ in range(1000):
            _ = hybrid_predict_top5(X)
        
        final_memory = process.memory_info().rss
        memory_increase = final_memory - initial_memory
        
        # Memory increase should be minimal (less than 100MB)
        assert memory_increase < 100 * 1024 * 1024


class TestEdgeCases:
    """Test edge cases and error handling"""
    
    def test_all_symptoms_present(self):
        """Test prediction with all symptoms present"""
        X = np.ones((1, len(SYMPTOMS)))
        results = hybrid_predict_top5(X)
        
        assert len(results) == 5
        assert all(r["probability"] > 0 for r in results)
    
    def test_no_symptoms_present(self):
        """Test prediction with no symptoms present"""
        X = np.zeros((1, len(SYMPTOMS)))
        results = hybrid_predict_top5(X)
        
        assert len(results) == 5
        # Should still return predictions (might be low confidence)
    
    def test_single_symptom(self):
        """Test prediction with single symptom"""
        X = np.zeros((1, len(SYMPTOMS)))
        X[0, 0] = 1  # Set first symptom
        
        results = hybrid_predict_top5(X)
        assert len(results) == 5


if __name__ == "__main__":
    pytest.main([__file__])