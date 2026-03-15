import { useState } from 'react';
import SymptomForm from '../components/SymptomForm';
import ResultCard from '../components/ResultCard';
import { predictDisease } from '../api/predict';
import './Home.css';

const Home = () => {
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handlePrediction = async (symptoms) => {
    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const data = await predictDisease(symptoms);
      setResult(data);
    } catch (err) {
      setError('Failed to get prediction. Please ensure the backend server is running.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="home-page">
      <header className="header">
        <div className="header-content">
          <h1>Smart Health Assistant</h1>
          <p className="subtitle">AI-based Disease Prediction and Drug Recommendation</p>
        </div>
      </header>

      <main className="main-content">
        <SymptomForm onSubmit={handlePrediction} loading={loading} />
        
        {error && (
          <div className="error-message">
            <span className="error-icon">⚠️</span>
            <span>{error}</span>
          </div>
        )}

        {result && <ResultCard result={result} />}
      </main>

      <footer className="footer">
        <p>⚕️ For educational purposes only. Consult a medical professional.</p>
      </footer>
    </div>
  );
};

export default Home;
