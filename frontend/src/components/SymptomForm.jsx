import { useState } from 'react';
import './SymptomForm.css';

const SYMPTOM_CATEGORIES = {
  'General': [
    'fever', 'fatigue', 'weakness', 'sweating', 'chills', 'loss_of_appetite', 'weight_loss'
  ],
  'Respiratory': [
    'cough', 'shortness_of_breath', 'sore_throat', 'runny_nose', 'chest_pain', 'wheezing'
  ],
  'Digestive': [
    'nausea', 'vomiting', 'diarrhea', 'abdominal_pain', 'constipation', 'bloating'
  ],
  'Neurological': [
    'headache', 'dizziness', 'confusion', 'seizures', 'numbness', 'blurred_vision'
  ],
  'Musculoskeletal': [
    'muscle_pain', 'joint_pain', 'back_pain', 'stiffness', 'swelling'
  ],
  'Mental / Emotional': [
    'anxiety', 'depression', 'insomnia', 'irritability', 'mood_swings'
  ]
};

const SymptomForm = ({ onSubmit, loading }) => {
  const [selectedSymptoms, setSelectedSymptoms] = useState([]);
  const [searchTerm, setSearchTerm] = useState('');
  const [expandedCategories, setExpandedCategories] = useState({
    'General': true,
    'Respiratory': true,
    'Digestive': false,
    'Neurological': false,
    'Musculoskeletal': false,
    'Mental / Emotional': false
  });

  const toggleSymptom = (symptom) => {
    setSelectedSymptoms(prev => 
      prev.includes(symptom)
        ? prev.filter(s => s !== symptom)
        : [...prev, symptom]
    );
  };

  const removeSymptom = (symptom) => {
    setSelectedSymptoms(prev => prev.filter(s => s !== symptom));
  };

  const toggleCategory = (category) => {
    setExpandedCategories(prev => ({
      ...prev,
      [category]: !prev[category]
    }));
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    if (selectedSymptoms.length >= 3) {
      onSubmit(selectedSymptoms);
    }
  };

  const filterSymptoms = (symptoms) => {
    if (!searchTerm) return symptoms;
    return symptoms.filter(s => 
      s.toLowerCase().includes(searchTerm.toLowerCase())
    );
  };

  return (
    <form className="symptom-form" onSubmit={handleSubmit}>
      <h2>Select Your Symptoms</h2>
      <p className="form-subtitle">Choose at least 3 symptoms for accurate prediction</p>

      <div className="search-box">
        <input
          type="text"
          placeholder="Search symptoms..."
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
          className="search-input"
        />
      </div>

      {selectedSymptoms.length > 0 && (
        <div className="selected-symptoms">
          <div className="selected-label">Selected ({selectedSymptoms.length}):</div>
          <div className="symptom-chips">
            {selectedSymptoms.map(symptom => (
              <div key={symptom} className="symptom-chip">
                <span>{symptom.replace(/_/g, ' ')}</span>
                <button
                  type="button"
                  onClick={() => removeSymptom(symptom)}
                  className="chip-remove"
                  disabled={loading}
                >
                  ×
                </button>
              </div>
            ))}
          </div>
        </div>
      )}

      <div className="symptom-categories">
        {Object.entries(SYMPTOM_CATEGORIES).map(([category, symptoms]) => {
          const filteredSymptoms = filterSymptoms(symptoms);
          if (searchTerm && filteredSymptoms.length === 0) return null;

          return (
            <div key={category} className="category-section">
              <button
                type="button"
                className="category-header"
                onClick={() => toggleCategory(category)}
              >
                <span className="category-name">{category}</span>
                <span className={`category-icon ${expandedCategories[category] ? 'expanded' : ''}`}>
                  ▼
                </span>
              </button>
              
              {expandedCategories[category] && (
                <div className="symptom-pills">
                  {filteredSymptoms.map(symptom => (
                    <button
                      key={symptom}
                      type="button"
                      className={`symptom-pill ${selectedSymptoms.includes(symptom) ? 'selected' : ''}`}
                      onClick={() => toggleSymptom(symptom)}
                      disabled={loading}
                    >
                      {symptom.replace(/_/g, ' ')}
                    </button>
                  ))}
                </div>
              )}
            </div>
          );
        })}
      </div>

      <button 
        type="submit" 
        className="submit-btn"
        disabled={loading || selectedSymptoms.length < 3}
      >
        {loading ? (
          <>
            <span className="spinner"></span>
            Analyzing...
          </>
        ) : (
          'Predict Disease'
        )}
      </button>
      
      {selectedSymptoms.length > 0 && selectedSymptoms.length < 3 && (
        <p className="validation-message">
          Please select at least {3 - selectedSymptoms.length} more symptom(s)
        </p>
      )}
    </form>
  );
};

export default SymptomForm;
