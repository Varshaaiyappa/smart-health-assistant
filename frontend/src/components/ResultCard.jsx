import { useEffect, useState } from 'react';
import { PieChart, Pie, Tooltip, Legend, ResponsiveContainer, Cell } from 'recharts';
import './ResultCard.css';

const ResultCard = ({ result }) => {
  const [isVisible, setIsVisible] = useState(false);

  useEffect(() => {
    if (result) {
      setIsVisible(false);
      setTimeout(() => setIsVisible(true), 50);
    }
  }, [result]);

  if (!result) return null;

  // Use actual prediction_insights from backend response
  const chartData = result.prediction_insights && result.prediction_insights.length > 0
    ? result.prediction_insights.map((item, index) => ({
        disease: item.disease,
        confidence: item.probability,
        isPredicted: index === 0 // First item is the predicted disease
      }))
    : [];

  // Color palette for doughnut chart
  const COLORS = ['#14b8a6', '#3b82f6', '#8b5cf6', '#f59e0b', '#ef4444'];

  const CustomTooltip = ({ active, payload }) => {
    if (active && payload && payload.length) {
      return (
        <div className="custom-tooltip">
          <p className="tooltip-disease">{payload[0].payload.disease}</p>
          <p className="tooltip-confidence">{`Confidence: ${payload[0].value}%`}</p>
        </div>
      );
    }
    return null;
  };

  return (
    <div className={`result-card ${isVisible ? 'fade-in' : ''}`}>
      <h2>Prediction Results</h2>
      
      <div className="result-main">
        <div className="disease-section">
          <div className="disease-label">Predicted Disease</div>
          <div className="disease-name">{result.predicted_disease}</div>
          
          {result.confidence !== undefined && (
            <div className="confidence-section">
              <div className="confidence-label">Confidence</div>
              <div className="confidence-bar">
                <div 
                  className="confidence-fill" 
                  style={{ width: `${result.confidence}%` }}
                ></div>
              </div>
              <div className="confidence-value">{result.confidence}%</div>
            </div>
          )}
          
          {result.recommendation && (
            <div className="recommendation-box">
              <div className="recommendation-icon">ℹ️</div>
              <div className="recommendation-text">{result.recommendation}</div>
            </div>
          )}
        </div>
      </div>

      <div className="drugs-section">
        <h3>Drug Recommendations</h3>
        {result.drugs && result.drugs.length > 0 ? (
          <div className="drug-grid">
            {result.drugs.map((drug, index) => (
              <div key={index} className="drug-card">
                <div className="drug-icon">💊</div>
                <div className="drug-name">{drug}</div>
              </div>
            ))}
          </div>
        ) : (
          <div className="no-drugs-message">
            <div className="consult-icon">🏥</div>
            <p>Consult a doctor</p>
          </div>
        )}
      </div>

      <div className="insights-section">
        <h3>Prediction Insights</h3>
        {chartData.length > 0 ? (
          <div className="chart-container">
            <ResponsiveContainer width="100%" height={400}>
              <PieChart>
                <Pie
                  data={chartData}
                  cx="50%"
                  cy="50%"
                  innerRadius={60}
                  outerRadius={120}
                  paddingAngle={2}
                  dataKey="confidence"
                  animationDuration={800}
                >
                  {chartData.map((entry, index) => (
                    <Cell 
                      key={`cell-${index}`} 
                      fill={COLORS[index % COLORS.length]} 
                    />
                  ))}
                </Pie>
                <Tooltip content={<CustomTooltip />} />
                <Legend 
                  wrapperStyle={{ paddingTop: '20px' }}
                  formatter={(value, entry) => entry.payload.disease}
                />
              </PieChart>
            </ResponsiveContainer>
            <p className="chart-note">
              * Chart shows model confidence distribution across top predicted diseases
            </p>
          </div>
        ) : (
          <div className="no-insights">
            <p>No insights available</p>
          </div>
        )}
      </div>
    </div>
  );
};

export default ResultCard;
